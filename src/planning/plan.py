from __future__ import annotations
from typing import List, Dict, Optional, Literal
from pydantic import BaseModel, Field

class FrameOutline(BaseModel):
    frame: int
    intent: str
    facts: List[str] = Field(default_factory=list)

class ExtendedModule(BaseModel):
    type: Literal["timeline","background","faq","whos_who","numbers"] = "background"
    scope: Optional[str] = None
    topic: Optional[str] = None
    questions: List[str] = Field(default_factory=list)
    include_if: Optional[str] = None

class ContentPlan(BaseModel):
    objective: str
    angle_primary: str = "OTHER"
    angle_secondary: Optional[str] = None
    tone: str = "neutral_analytic"
    reading_level: str = "intermediate"
    density: str = "medium"
    must_include_fact_ids: List[str] = Field(default_factory=list)
    optional_fact_ids: List[str] = Field(default_factory=list)
    avoid_fact_ids: List[str] = Field(default_factory=list)
    frame_outline: List[FrameOutline] = Field(default_factory=list)
    extended_modules: List[ExtendedModule] = Field(default_factory=list)
