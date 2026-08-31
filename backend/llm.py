"""
LLM interaction and API handling.

Talks to OpenRouter's OpenAI-compatible chat completions endpoint
(https://openrouter.ai/api/v1/chat/completions), which forwards
temperature/top_k/top_p to whichever underlying model supports them.
"""

import os
import time
from typing import Dict, Any, Tuple

import httpx

from config import get_model_config, AVAILABLE_MODELS

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def truncate_prompt(prompt: str, context_limit: int) -> Tuple[str, int, bool]:
    """
    Truncate prompt to fit within context limit.

    Returns: (truncated_prompt, actual_token_count, was_truncated)
    """
    # Simple token estimation: approximately 1 token per 4 characters
    # This is a rough estimate; actual tokenization would be more precise
    estimated_tokens = len(prompt) // 4

    if estimated_tokens > context_limit:
        # Truncate based on ratio
        truncate_ratio = context_limit / estimated_tokens
        truncated = prompt[: int(len(prompt) * truncate_ratio)]
        # Re-estimate
        actual_tokens = len(truncated) // 4
        return truncated, actual_tokens, True

    return prompt, estimated_tokens, False


def call_gemini_api(
    model: str,
    prompt: str,
    temperature: float,
    top_k: int,
    context_limit: int,
    max_output_tokens: int,
) -> Dict[str, Any]:
    """
    Call the selected model via OpenRouter with specified parameters.

    Returns a dict with output, token counts, latency, and cost.

    Note: function name kept as `call_gemini_api` to avoid touching every
    call site in main.py; it now routes through OpenRouter, not Gemini
    directly.
    """
    try:
        api_key = os.getenv("OPENROUTER_API_KEY")

        if not api_key:
            return {
                "error": "Missing API key. Set OPENROUTER_API_KEY environment variable "
                "(get one at https://openrouter.ai/keys)",
                "output": "",
                "latency_ms": 0,
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
                "estimated_cost": 0,
            }

        model_config = get_model_config(model)
        or_model_id = model_config.get("or_model_id", model)

        # Truncate prompt to context limit
        truncated_prompt, input_tokens, was_truncated = truncate_prompt(
            prompt, context_limit
        )

        # Build request body. Only include temperature/top_k if this model
        # actually supports them (some models, like Gemini 3.6+ Flash,
        # silently ignore them; OpenRouter also drops anything a specific
        # provider genuinely can't take, e.g. top_k for OpenAI models).
        payload: Dict[str, Any] = {
            "model": or_model_id,
            "messages": [{"role": "user", "content": truncated_prompt}],
            "max_tokens": max_output_tokens,
        }
        if model_config.get("supports_temp", True):
            payload["temperature"] = temperature
        if model_config.get("supports_top_k", True):
            payload["top_k"] = top_k

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        # Measure latency
        start_time = time.time()
        with httpx.Client(timeout=60.0) as client:
            response = client.post(OPENROUTER_URL, headers=headers, json=payload)
        latency_ms = (time.time() - start_time) * 1000

        if response.status_code != 200:
            error_detail = response.text
            try:
                error_json = response.json()
                error_detail = error_json.get("error", {}).get("message", error_detail)
            except Exception:
                pass
            raise RuntimeError(f"HTTP {response.status_code}: {error_detail}")

        data = response.json()

        # Extract output
        choices = data.get("choices", [])
        output_text = ""
        if choices:
            output_text = choices[0].get("message", {}).get("content", "") or ""

        # Get token usage (OpenAI-compatible "usage" object)
        usage = data.get("usage", {}) or {}
        actual_input_tokens = usage.get("prompt_tokens", input_tokens)
        output_tokens = usage.get("completion_tokens", 0)
        total_tokens = usage.get(
            "total_tokens", actual_input_tokens + output_tokens
        )

        # Calculate cost (approximate — OpenRouter's own dashboard has the
        # authoritative per-request cost)
        pricing = model_config.get("pricing", {})
        input_cost = (actual_input_tokens / 1_000_000) * pricing.get(
            "input_per_million", 0
        )
        output_cost = (output_tokens / 1_000_000) * pricing.get(
            "output_per_million", 0
        )
        estimated_cost = input_cost + output_cost

        result = {
            "output": output_text,
            "latency_ms": latency_ms,
            "input_tokens": actual_input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "estimated_cost": round(estimated_cost, 6),
            "was_truncated": was_truncated,
            "truncation_note": f"Input truncated to {context_limit} tokens"
            if was_truncated
            else None,
            "sampling_params_applied": {
                "temperature": model_config.get("supports_temp", True),
                "top_k": model_config.get("supports_top_k", True),
            },
        }

        return result

    except Exception as e:
        import traceback

        error_msg = f"API Error: {str(e)}"
        print(f"\n❌ ERROR in call_gemini_api: {error_msg}")
        print(f"Exception type: {type(e).__name__}")
        print(traceback.format_exc())
        return {
            "error": error_msg,
            "output": "",
            "latency_ms": 0,
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "estimated_cost": 0,
        }


def validate_parameters(
    model: str,
    temperature: float,
    top_k: int,
    context_limit: int,
    max_output_tokens: int,
) -> Tuple[bool, str]:
    """
    Validate that parameters are within acceptable ranges for the model.

    Returns: (is_valid, error_message)
    """
    if model not in AVAILABLE_MODELS:
        return False, f"Model '{model}' not supported"

    config = get_model_config(model)

    if config["supports_temp"]:
        if not (config["temp_min"] <= temperature <= config["temp_max"]):
            return (
                False,
                f"Temperature must be between {config['temp_min']} and {config['temp_max']}",
            )

    if config["supports_top_k"]:
        if not (config["top_k_min"] <= top_k <= config["top_k_max"]):
            return (
                False,
                f"Top-K must be between {config['top_k_min']} and {config['top_k_max']}",
            )

    if config["supports_max_output_tokens"]:
        if not (
            config["max_output_tokens_min"]
            <= max_output_tokens
            <= config["max_output_tokens_max"]
        ):
            return (
                False,
                f"Max output tokens must be between {config['max_output_tokens_min']} and {config['max_output_tokens_max']}",
            )

    if context_limit <= 0 or context_limit > config["context_window"]:
        return False, f"Context limit must be between 1 and {config['context_window']}"

    return True, ""
