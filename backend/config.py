"""
Configuration and defaults for LLM Parameter Playground.
"""

from typing import Dict, Any

# Gemini model configurations
#
# NOTE ON SAMPLING PARAMETERS: as of the Gemini 3.x generation, Google has
# removed support for temperature/top_p/top_k as generation parameters
# (Gemini 3.6 Flash onward silently ignores them; see Google's migration
# guidance at https://ai.google.dev/gemini-api/docs/latest-model). That's
# why cranking temperature/top_k on those models had no visible effect.
# They're kept here (marked as unsupported) so the UI can show why, and the
# Gemini 2.5 models are included because they still honor these parameters
# and are what this playground needs to actually demonstrate the effect.
GEMINI_MODELS = {
    "models/gemini-2.5-flash": {
        "display_name": "Gemini 2.5 Flash",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 0.3,
            "output_per_million": 2.5,
        },
    },
    "models/gemini-2.5-flash-lite": {
        "display_name": "Gemini 2.5 Flash-Lite",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 0.1,
            "output_per_million": 0.4,
        },
    },
    "models/gemini-2.5-pro": {
        "display_name": "Gemini 2.5 Pro",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 1.25,
            "output_per_million": 10.0,
        },
    },
    "models/gemini-3.6-flash": {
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 1.5,
            "output_per_million": 7.5,
        },
    },
    "models/gemini-3.7-flash": {
        "display_name": "Gemini 3.7 Flash (temp/top-k deprecated by Google)",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 0.75,
            "output_per_million": 3.75,
        },
    },
    "models/gemini-3.5-flash": {
        "display_name": "Gemini 3.5 Flash (temp/top-k deprecated by Google)",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 1.5,
            "output_per_million": 9.0,
        },
    },
}

# Defaults
DEFAULT_MODEL = "models/gemini-2.5-flash"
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
    return GEMINI_MODELS.get(model_name, GEMINI_MODELS[DEFAULT_MODEL])


def get_available_models() -> Dict[str, Dict[str, Any]]:
    """Return all available models."""
    return GEMINI_MODELS
