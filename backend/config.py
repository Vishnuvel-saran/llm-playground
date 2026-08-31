"""
Configuration and defaults for LLM Parameter Playground.

Backend: OpenRouter (https://openrouter.ai) — a single API key gives access
to models from many providers through one OpenAI-compatible endpoint. This
sidesteps two Google-specific headaches:
  1. Google now blocks fresh API keys/projects from the Gemini 2.5 models
     ahead of their official shutdown, even though they're still listed.
  2. Gemini 3.5/3.6/3.7 Flash silently ignore temperature/top_p/top_k
     entirely (Google's own deprecation, see
     https://ai.google.dev/gemini-api/docs/latest-model).
OpenRouter forwards temperature/top_k to whichever model actually supports
them, so this playground can demonstrate the effect reliably.
"""

from typing import Dict, Any

# Models available through OpenRouter, with metadata for the UI/validation.
# "or_model_id" is the exact model string OpenRouter expects.
AVAILABLE_MODELS = {
    "meta-llama/llama-3.1-8b-instruct": {
        "or_model_id": "meta-llama/llama-3.1-8b-instruct",
        "display_name": "Llama 3.1 8B Instruct",
        "supports_temp": True,
        "supports_top_k": True,
        "supports_top_p": True,
        "supports_max_output_tokens": True,
        "temp_min": 0.0,
        "temp_max": 2.0,
        "top_k_min": 1,
        "top_k_max": 100,
        "max_output_tokens_min": 1,
        "max_output_tokens_max": 8000,
        "context_window": 128000,
        "pricing": {
            "input_per_million": 0.02,
            "output_per_million": 0.03,
        },
    },
    "mistralai/mistral-7b-instruct": {
        "or_model_id": "mistralai/mistral-7b-instruct",
        "display_name": "Mistral 7B Instruct",
        "supports_temp": True,
        "supports_top_k": True,
        "supports_top_p": True,
        "supports_max_output_tokens": True,
        "temp_min": 0.0,
        "temp_max": 2.0,
        "top_k_min": 1,
        "top_k_max": 100,
        "max_output_tokens_min": 1,
        "max_output_tokens_max": 8000,
        "context_window": 32000,
        "pricing": {
            "input_per_million": 0.03,
            "output_per_million": 0.055,
        },
    },
    "qwen/qwen-2.5-72b-instruct": {
        "or_model_id": "qwen/qwen-2.5-72b-instruct",
        "display_name": "Qwen 2.5 72B Instruct",
        "supports_temp": True,
        "supports_top_k": True,
        "supports_top_p": True,
        "supports_max_output_tokens": True,
        "temp_min": 0.0,
        "temp_max": 2.0,
        "top_k_min": 1,
        "top_k_max": 100,
        "max_output_tokens_min": 1,
        "max_output_tokens_max": 8000,
        "context_window": 131000,
        "pricing": {
            "input_per_million": 0.13,
            "output_per_million": 0.4,
        },
    },
    "google/gemini-2.5-flash": {
        "or_model_id": "google/gemini-2.5-flash",
        "display_name": "Gemini 2.5 Flash (via OpenRouter)",
        "supports_temp": True,
        "supports_top_k": True,
        "supports_top_p": True,
        "supports_max_output_tokens": True,
        "temp_min": 0.0,
        "temp_max": 2.0,
        "top_k_min": 1,
        "top_k_max": 64,
        "max_output_tokens_min": 1,
        "max_output_tokens_max": 8000,
        "context_window": 1000000,
        "pricing": {
            "input_per_million": 0.3,
            "output_per_million": 2.5,
        },
    },
    "google/gemini-3.6-flash": {
        "or_model_id": "google/gemini-3.6-flash",
        "display_name": "Gemini 3.6 Flash (temp/top-k deprecated by Google)",
        "supports_temp": False,
        "supports_top_k": False,
        "supports_top_p": False,
        "supports_max_output_tokens": True,
        "temp_min": 0.0,
        "temp_max": 2.0,
        "top_k_min": 1,
        "top_k_max": 100,
        "max_output_tokens_min": 1,
        "max_output_tokens_max": 8000,
        "context_window": 1000000,
        "pricing": {
            "input_per_million": 1.5,
            "output_per_million": 7.5,
        },
    },
}

# Defaults — Llama 3.1 8B is cheap, fast, and reliably honors both params,
# so it's a good default for actually seeing the temperature/top_k effect.
DEFAULT_MODEL = "meta-llama/llama-3.1-8b-instruct"
DEFAULT_TEMPERATURE = 0.7
DEFAULT_TOP_K = 40
DEFAULT_CONTEXT_LIMIT = 8000  # tokens
DEFAULT_MAX_OUTPUT_TOKENS = 500

# Context limit options
CONTEXT_LIMIT_OPTIONS = [2000, 4000, 8000, 16000, 32000]

# Maximum output token options
MAX_OUTPUT_TOKEN_OPTIONS = [100, 300, 500, 1000, 2000]


def get_model_config(model_name: str) -> Dict[str, Any]:
    """Get configuration for a specific model."""
    return AVAILABLE_MODELS.get(model_name, AVAILABLE_MODELS[DEFAULT_MODEL])


def get_available_models() -> Dict[str, Dict[str, Any]]:
    """Return all available models."""
    return AVAILABLE_MODELS
