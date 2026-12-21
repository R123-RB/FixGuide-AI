"""FastAPI request/response schemas."""
from __future__ import annotations

from pydantic import BaseModel, Field
from fixguide.models.domain import ProductCategory, RiskLevel


class ProductIdentifyRequest(BaseModel):
    image_base64: str = Field(..., description="Base64 encoded product photo")


class ProductIdentifyResponse(BaseModel):
    category: ProductCategory
    device_name: str
    brand: str = "Unknown"
    model: str = "Unknown"
    confidence: float
    visual_condition: str | None = None


class StartRepairRequest(BaseModel):
    category: ProductCategory
    product_id: str | None = None
    device_name: str | None = Field(default=None, description="Device brand and model name, e.g. Sony PS5 DualSense")
    problem_description: str = Field(..., min_length=10, max_length=2000)
    user_skill_level: str = "beginner"
    available_tools: list[str] = Field(default_factory=list)
    image_base64: str | None = None


class StartRepairResponse(BaseModel):
    session_id: str
    risk_level: RiskLevel
    first_step: dict | None = None
    message: str


class StepVerifyRequest(BaseModel):
    session_id: str
    image_base64: str = Field(..., description="Base64 encoded progress photo")
    user_notes: str | None = Field(default=None, description="User notes or observations accompanying the photo")


class StepVerifyResponse(BaseModel):
    session_id: str
    step_number: int
    matches_expected: bool
    feedback: str
    next_step: dict | None = None
    is_complete: bool
    final_checklist: list[str] = Field(default_factory=list)


class StepQuestionRequest(BaseModel):
    session_id: str
    question: str = Field(..., min_length=2, max_length=1000, description="User question about the current step")
    image_base64: str | None = Field(default=None, description="Optional photo of the current step context")


class StepQuestionResponse(BaseModel):
    session_id: str
    answer: str


class HealthResponse(BaseModel):
    status: str
    version: str