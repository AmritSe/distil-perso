from __future__ import annotations
from typing import List, Dict
from pydantic import BaseModel, Field

class Card(BaseModel):
    frame: int
    lines: List[str] = Field(default_factory=list)

class RenderedOutput(BaseModel):
    cards: List[Card] = Field(default_factory=list)
    extended_summary: Dict[str, object] = Field(default_factory=dict)
    used_fact_ids: List[str] = Field(default_factory=list)
    citations: List[Dict[str, object]] = Field(default_factory=list)
