"""
Request/response data models for the API.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class GenerateRequest(BaseModel):
    """Request to generate LLM output."""

    model: str
    prompt: str
    temperature: float = 0.7
    top_k: int = 40
    context_limit: int = 8000
    max_output_tokens: int = 500


class ExperimentMetrics(BaseModel):
    """Metrics from an experiment."""

    latency_ms: float
    input_tokens: int
    output_tokens: int
    total_tokens: int
    estimated_cost: float


class GenerateResponse(BaseModel):
    """Response from LLM generation."""

    output: str
    model: str
    latency_ms: float
    input_tokens: int
    output_tokens: int
    total_tokens: int
    estimated_cost: float
    parameters: Dict[str, Any]
    sampling_params_applied: Optional[Dict[str, bool]] = None
    error: Optional[str] = None


class ExperimentRecord(BaseModel):
    """A single experiment record for history."""

    id: int
    model: str
    prompt: str
    temperature: float
    top_k: int
    context_limit: int
    max_output_tokens: int
    output: str
    latency_ms: float
    input_tokens: int
    output_tokens: int
    total_tokens: int
    estimated_cost: float
    timestamp: str


class ModelInfo(BaseModel):
    """Information about an available model."""

    name: str
    display_name: str
    supports_temp: bool
    supports_top_k: bool
    supports_top_p: bool
    supports_max_output_tokens: bool
    temp_min: float
    temp_max: float
    top_k_min: int
    top_k_max: int
    max_output_tokens_min: int
    max_output_tokens_max: int
    context_window: int
