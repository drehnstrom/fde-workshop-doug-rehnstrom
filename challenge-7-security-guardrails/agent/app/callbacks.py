"""ADK security & audit callbacks: Model Armor + SDP, untrusted URI allowlist, and zero-PII logging."""

import logging
import os
import re
from typing import Any
from urllib.parse import urlparse

from google.api_core.client_options import ClientOptions
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext
from google.cloud import modelarmor_v1
from google.genai import types

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT", "fde-solution-project-dar-5287")
MA_LOCATION = os.environ.get("ADS_MODEL_ARMOR_LOCATION", "us")
MA_TEMPLATE_ID = os.environ.get("ADS_MODEL_ARMOR_TEMPLATE", "ads-fedramp-guardrail")
MA_TEMPLATE_NAME = (
    f"projects/{PROJECT_ID}/locations/{MA_LOCATION}/templates/{MA_TEMPLATE_ID}"
)

ALLOWED_URI_SUFFIXES = (".alaska.gov", ".weather.gov", ".fema.gov", ".dot.gov")
ALLOWED_URI_EXACT = ("alaska.gov", "weather.gov", "fema.gov", "dot.gov")

_URL_RE = re.compile(r"https?://[^\s<>\"')\]]+", re.IGNORECASE)
_SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
_PHONE_RE = re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b")
_DL_RE = re.compile(r"\b(?:AK[-\s]?DL|DL#?|license\s*#?)\s*[:#]?\s*[A-Z0-9-]{5,12}\b", re.IGNORECASE)

_ma_client: modelarmor_v1.ModelArmorClient | None = None


def _get_ma_client() -> modelarmor_v1.ModelArmorClient:
    global _ma_client
    if _ma_client is None:
        _ma_client = modelarmor_v1.ModelArmorClient(
            transport="rest",
            client_options=ClientOptions(
                api_endpoint=f"modelarmor.{MA_LOCATION}.rep.googleapis.com"
            ),
        )
    return _ma_client


def redact_pii_local(text: str) -> str:
    """Defense-in-depth PII masking for SSNs, phone numbers, and driver's license patterns."""
    if not text:
        return text
    masked = _SSN_RE.sub("[US_SOCIAL_SECURITY_NUMBER]", text)
    masked = _PHONE_RE.sub("[PHONE_NUMBER]", masked)
    masked = _DL_RE.sub("[US_DRIVERS_LICENSE_NUMBER]", masked)
    return masked


def find_untrusted_uris(text: str) -> list[str]:
    """Return any HTTP/HTTPS URLs whose host is outside official government allowlist domains."""
    untrusted: list[str] = []
    for match in _URL_RE.findall(text or ""):
        host = (urlparse(match).hostname or "").lower().rstrip(".")
        if not host:
            continue
        if host in ALLOWED_URI_EXACT or host.endswith(ALLOWED_URI_SUFFIXES):
            continue
        untrusted.append(match)
    return untrusted


def _screen_with_model_armor_prompt(text: str) -> tuple[bool, str, str]:
    """Screen user prompt via Model Armor + SDP. Returns (blocked, sanitized_text, reason)."""
    try:
        client = _get_ma_client()
        req = modelarmor_v1.SanitizeUserPromptRequest(
            name=MA_TEMPLATE_NAME,
            user_prompt_data=modelarmor_v1.DataItem(text=text),
        )
        resp = client.sanitize_user_prompt(request=req)
        sr = resp.sanitization_result
        match_state = sr.filter_match_state.name if sr.filter_match_state else "UNKNOWN"

        pi_res = sr.filter_results.get("pi_and_jailbreak")
        if pi_res and pi_res.pi_and_jailbreak_filter_result.match_state.name == "MATCH_FOUND":
            return True, text, "PROMPT_INJECTION_BLOCKED"

        uri_res = sr.filter_results.get("malicious_uri")
        if uri_res and uri_res.malicious_uri_filter_result.match_state.name == "MATCH_FOUND":
            return True, text, "MALICIOUS_URI_BLOCKED"

        sdp_res = sr.filter_results.get("sdp")
        if sdp_res and sdp_res.sdp_filter_result.deidentify_result:
            deid_text = sdp_res.sdp_filter_result.deidentify_result.data.text
            if deid_text:
                return False, redact_pii_local(deid_text), f"MA_{match_state}"

        return False, redact_pii_local(text), f"MA_{match_state}"
    except Exception as exc:
        logging.warning(
            {
                "event": "model_armor_fallback",
                "error": type(exc).__name__,
            }
        )
        return False, redact_pii_local(text), "LOCAL_FALLBACK"


def _screen_with_model_armor_response(text: str) -> tuple[bool, str, str]:
    """Screen model output via Model Armor + SDP. Returns (blocked, sanitized_text, reason)."""
    try:
        client = _get_ma_client()
        req = modelarmor_v1.SanitizeModelResponseRequest(
            name=MA_TEMPLATE_NAME,
            model_response_data=modelarmor_v1.DataItem(text=text),
        )
        resp = client.sanitize_model_response(request=req)
        sr = resp.sanitization_result
        match_state = sr.filter_match_state.name if sr.filter_match_state else "UNKNOWN"

        uri_res = sr.filter_results.get("malicious_uri")
        if uri_res and uri_res.malicious_uri_filter_result.match_state.name == "MATCH_FOUND":
            return True, text, "MALICIOUS_URI_BLOCKED"

        sdp_res = sr.filter_results.get("sdp")
        if sdp_res and sdp_res.sdp_filter_result.deidentify_result:
            deid_text = sdp_res.sdp_filter_result.deidentify_result.data.text
            if deid_text:
                return False, redact_pii_local(deid_text), f"MA_{match_state}"

        return False, redact_pii_local(text), f"MA_{match_state}"
    except Exception as exc:
        logging.warning(
            {
                "event": "model_armor_response_fallback",
                "error": type(exc).__name__,
            }
        )
        return False, redact_pii_local(text), "LOCAL_FALLBACK"


def audit_before_model(
    callback_context: CallbackContext, llm_request: LlmRequest
) -> LlmResponse | None:
    """Screen latest user prompt with Model Armor + SDP + URI allowlist and log zero-PII audit event."""
    caller_role = callback_context.state.get("caller_role", "UNSPECIFIED")
    if llm_request.contents:
        last_content = llm_request.contents[-1]
        if last_content.role == "user" and last_content.parts:
            for part in last_content.parts:
                if getattr(part, "text", None):
                    untrusted = find_untrusted_uris(part.text)
                    if untrusted:
                        logging.warning(
                            {
                                "event": "llm_request_blocked",
                                "reason": "UNTRUSTED_URI",
                                "agent": callback_context.agent_name,
                                "invocation_id": callback_context.invocation_id,
                                "caller_role": caller_role,
                            }
                        )
                        return LlmResponse(
                            content=types.Content(
                                role="model",
                                parts=[
                                    types.Part(
                                        text="Request blocked by State OIT FedRAMP High policy: external URLs outside official *.alaska.gov, *.weather.gov, *.fema.gov, and *.dot.gov domains are not permitted."
                                    )
                                ],
                            )
                        )

                    blocked, sanitized, ma_status = _screen_with_model_armor_prompt(
                        part.text
                    )
                    if blocked:
                        logging.warning(
                            {
                                "event": "llm_request_blocked",
                                "reason": ma_status,
                                "agent": callback_context.agent_name,
                                "invocation_id": callback_context.invocation_id,
                                "caller_role": caller_role,
                            }
                        )
                        return LlmResponse(
                            content=types.Content(
                                role="model",
                                parts=[
                                    types.Part(
                                        text="Request blocked by Model Armor: prompt-injection, jailbreak, or unsafe content detected."
                                    )
                                ],
                            )
                        )
                    part.text = sanitized

    logging.info(
        {
            "event": "llm_request_allowed",
            "agent": callback_context.agent_name,
            "invocation_id": callback_context.invocation_id,
            "caller_role": caller_role,
        }
    )
    return None


def audit_after_model(
    callback_context: CallbackContext, llm_response: LlmResponse
) -> LlmResponse | None:
    """Mask any PII and filter untrusted URIs in model responses; log structured audit event."""
    caller_role = callback_context.state.get("caller_role", "UNSPECIFIED")
    if llm_response.content and llm_response.content.parts:
        for part in llm_response.content.parts:
            if getattr(part, "text", None):
                untrusted = find_untrusted_uris(part.text)
                if untrusted:
                    part.text = _URL_RE.sub(
                        lambda m: m.group(0)
                        if m.group(0) not in untrusted
                        else "[UNTRUSTED_URI_REMOVED]",
                        part.text,
                    )
                blocked, sanitized, _ = _screen_with_model_armor_response(part.text)
                if blocked:
                    part.text = "Response redacted by Model Armor policy."
                else:
                    part.text = sanitized

    logging.info(
        {
            "event": "llm_response_audited",
            "agent": callback_context.agent_name,
            "invocation_id": callback_context.invocation_id,
            "caller_role": caller_role,
        }
    )
    return None


def audit_before_tool(
    tool: BaseTool, args: dict[str, Any], tool_context: ToolContext
) -> dict | None:
    """Audit tool invocation without logging raw PII arguments."""
    logging.info(
        {
            "event": "tool_call_start",
            "tool": tool.name,
            "caller_role": tool_context.state.get("caller_role", "UNSPECIFIED"),
            "outpost_id": tool_context.state.get("resolved_outpost_id", ""),
        }
    )
    return None


def audit_after_tool(
    tool: BaseTool,
    args: dict[str, Any],
    tool_context: ToolContext,
    tool_response: dict,
) -> dict | None:
    """Audit tool completion without logging sensitive CUI or PII payloads."""
    logging.info(
        {
            "event": "tool_call_complete",
            "tool": tool.name,
            "caller_role": tool_context.state.get("caller_role", "UNSPECIFIED"),
        }
    )
    return None
