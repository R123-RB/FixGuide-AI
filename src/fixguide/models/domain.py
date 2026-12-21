"""Core domain models — shared across pipeline, graph, API."""
from __future__ import annotations

from enum import Enum
from typing import Literal
from pydantic import BaseModel, Field


class ProductCategory(str, Enum):
    GAME_CONTROLLER = "game_controller"
    WIRED_HEADPHONES = "wired_headphones"
    LAMP = "lamp"
    REMOTE_CONTROL = "remote_control"
    TABLE_FAN = "table_fan"
    KEYBOARD = "keyboard"


class RiskLevel(str, Enum):
    SAFE = "safe"
    CAUTION = "caution"
    HIGH_RISK = "high_risk"
    BLOCKED = "blocked"


class RepairChunk(BaseModel):
    """A retrievable unit of repair knowledge."""
    chunk_id: str
    source: str
    source_id: str
    category: ProductCategory
    title: str
    text: str
    chunk_index: int
    total_chunks: int
    images: list[str] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)
    embedding: list[float] | None = None


class RepairStep(BaseModel):
    """A single generated repair step."""
    step_number: int
    instruction: str
    tools_required: list[str] = Field(default_factory=list)
    safety_flags: list[str] = Field(default_factory=list)
    components_involved: list[str] = Field(default_factory=list)
    expected_visual_state: str = ""
    source_chunks: list[str] = Field(default_factory=list)
    conditional_branches: dict[str, str] = Field(default_factory=dict)
    reference_images: list[str] = Field(default_factory=list)


class RepairSessionState(BaseModel):
    """LangGraph state — persists across steps."""
    session_id: str
    category: ProductCategory
    product_id: str | None = None
    problem_description: str
    user_skill_level: Literal["beginner", "intermediate", "experienced"] = "beginner"
    available_tools: list[str] = Field(default_factory=list)
    risk_level: RiskLevel = RiskLevel.SAFE
    current_step: int = 0
    steps: list[RepairStep] = Field(default_factory=list)
    completed_steps: list[int] = Field(default_factory=list)
    verification_history: list[dict] = Field(default_factory=list)
    is_complete: bool = False
    final_checklist: list[str] = Field(default_factory=list)