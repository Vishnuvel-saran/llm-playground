"""
Configuration and defaults for LLM Parameter Playground.
"""

from typing import Dict, Any

# Gemini model configurations
GEMINI_MODELS = {
    "models/gemini-3.6-flash": {
        "display_name": "Gemini 3.6 Flash",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 0.075,
            "output_per_million": 0.3,
        },
    },
    "models/gemini-3.7-flash": {
        "display_name": "Gemini 3.7 Flash",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 0.1,
            "output_per_million": 0.4,
        },
    },
    "models/gemini-3.5-flash": {
        "display_name": "Gemini 3.5 Flash",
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
        "context_window": 1000000,  # 1M tokens
        "pricing": {
            "input_per_million": 0.05,
            "output_per_million": 0.15,
        },
    },
}

# Defaults
DEFAULT_MODEL = "models/gemini-3.6-flash"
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
