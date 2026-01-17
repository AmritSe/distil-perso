from __future__ import annotations
from typing import List, Optional
from ..data_models import Fact, Angle, UserProfile, UserKnowledge
from .plan import ContentPlan, FrameOutline, ExtendedModule

class PlannerStub:
    def make_plan(
        self,
        user: UserProfile,
        knowledge: UserKnowledge,
        facts: List[Fact],
        angles: List[Angle]
    ) -> ContentPlan:
        # Select new facts first
        seen = set(knowledge.seen_fact_ids)
        new = [f for f in facts if f.fact_id not in seen]
        old = [f for f in facts if f.fact_id in seen]

        must = [f.fact_id for f in (new[:2] if new else facts[:1])]
        optional = [f.fact_id for f in (old[:1] if old else facts[1:2])]
        avoid = [f.fact_id for f in old[1:3]]

        angle_primary = angles[0].label if angles else "OTHER"

        frames = []
        if must:
            frames.append(FrameOutline(frame=1, intent="what_changed", facts=[must[0]]))
        if len(must) > 1:
            frames.append(FrameOutline(frame=2, intent="why_it_matters", facts=[must[1]]))
        if optional:
            frames.append(FrameOutline(frame=3, intent="context_if_needed", facts=[optional[0]]))
        frames.append(FrameOutline(frame=len(frames)+1, intent="what_to_watch_next", facts=[]))

        modules = [ExtendedModule(type="timeline", scope="since_last_seen")]
        return ContentPlan(
            objective="delta_update_for_user",
            angle_primary=angle_primary,
            angle_secondary=None,
            tone=user.tone,
            reading_level=user.reading_level,
            density="medium",
            must_include_fact_ids=must,
            optional_fact_ids=optional,
            avoid_fact_ids=avoid,
            frame_outline=frames,
            extended_modules=modules
        )
