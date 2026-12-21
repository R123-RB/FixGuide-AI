"""LangGraph state schema — extends domain state with graph-specific fields."""
from __future__ import annotations

from typing import Annotated, Literal
from langgraph.graph import add_messages
from pydantic import BaseModel, Field

from fixguide.models.domain import RepairSessionState, RepairStep, RiskLevel, ProductCategory


class GraphState(RepairSessionState):
    """Extended state for LangGraph with message passing."""
    messages: Annotated[list[dict], add_messages] = Field(default_factory=list)
    next_action: Literal["retrieve", "generate", "verify", "vision_check", "reassembly", "complete", "error"] = "retrieve"
    error: str | None = None
    retrieval_results: list[dict] = Field(default_factory=list)
    generation_output: dict | None = None
    verification_result: dict | None = None
    vision_result: dict | None = None
    vision_input: str | None = None  # base64 image
    user_notes: str | None = None  # optional user observation text
    retry_count: int = 0