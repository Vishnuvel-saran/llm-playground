"""
FastAPI backend for LLM Parameter Playground.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from models import GenerateRequest, GenerateResponse, ModelInfo
from llm import call_gemini_api, validate_parameters
from config import (
    get_available_models,
    DEFAULT_MODEL,
    DEFAULT_TEMPERATURE,
    DEFAULT_TOP_K,
    DEFAULT_CONTEXT_LIMIT,
    DEFAULT_MAX_OUTPUT_TOKENS,
    CONTEXT_LIMIT_OPTIONS,
    MAX_OUTPUT_TOKEN_OPTIONS,
)

# Load environment variables
load_dotenv()

app = FastAPI(title="LLM Parameter Playground API")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/api/models")
async def get_models():
    """Get available models and their configurations."""
    models = get_available_models()
    result = {}

    for model_name, config in models.items():
        result[model_name] = {
            "display_name": config.get("display_name"),
            "supports_temp": config.get("supports_temp", False),
            "supports_top_k": config.get("supports_top_k", False),
            "supports_top_p": config.get("supports_top_p", False),
            "supports_max_output_tokens": config.get(
                "supports_max_output_tokens", False
            ),
            "temp_min": config.get("temp_min", 0),
            "temp_max": config.get("temp_max", 2.0),
            "top_k_min": config.get("top_k_min", 1),
            "top_k_max": config.get("top_k_max", 100),
            "max_output_tokens_min": config.get("max_output_tokens_min", 1),
            "max_output_tokens_max": config.get("max_output_tokens_max", 8000),
            "context_window": config.get("context_window", 1000000),
        }

    return result


@app.get("/api/defaults")
async def get_defaults():
    """Get default parameter values."""
    return {
        "model": DEFAULT_MODEL,
        "temperature": DEFAULT_TEMPERATURE,
        "top_k": DEFAULT_TOP_K,
        "context_limit": DEFAULT_CONTEXT_LIMIT,
        "max_output_tokens": DEFAULT_MAX_OUTPUT_TOKENS,
        "context_limit_options": CONTEXT_LIMIT_OPTIONS,
        "max_output_token_options": MAX_OUTPUT_TOKEN_OPTIONS,
    }


@app.post("/api/generate")
async def generate(request: GenerateRequest) -> GenerateResponse:
    """
    Generate LLM output with specified parameters.
    """
    # Validate parameters
    is_valid, error_msg = validate_parameters(
        request.model,
        request.temperature,
        request.top_k,
        request.context_limit,
        request.max_output_tokens,
    )

    if not is_valid:
        raise HTTPException(status_code=400, detail=error_msg)

    # Call LLM API
    result = call_gemini_api(
        model=request.model,
        prompt=request.prompt,
        temperature=request.temperature,
        top_k=request.top_k,
        context_limit=request.context_limit,
        max_output_tokens=request.max_output_tokens,
    )

    # Check for API errors
    if "error" in result and result["error"]:
        print(f"\n❌ API Error returned: {result['error']}")
        raise HTTPException(status_code=500, detail=result["error"])

    return GenerateResponse(
        output=result["output"],
        model=request.model,
        latency_ms=result["latency_ms"],
        input_tokens=result["input_tokens"],
        output_tokens=result["output_tokens"],
        total_tokens=result["total_tokens"],
        estimated_cost=result["estimated_cost"],
        parameters={
            "temperature": request.temperature,
            "top_k": request.top_k,
            "context_limit": request.context_limit,
            "max_output_tokens": request.max_output_tokens,
        },
        sampling_params_applied=result.get("sampling_params_applied"),
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)
