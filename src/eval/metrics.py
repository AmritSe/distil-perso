from __future__ import annotations
from typing import List, Set, Dict
from ..planning.plan import ContentPlan
from ..realization.renderer import RenderedOutput

def novelty(plan: ContentPlan, seen_fact_ids: List[str]) -> Dict[str, float]:
    seen: Set[str] = set(seen_fact_ids)
    must = set(plan.must_include_fact_ids)
    opt = set(plan.optional_fact_ids)
    total = len(must | opt)
    if total == 0:
        return {"novelty_ratio": 0.0, "new_facts": 0, "total": 0}
    new = len((must | opt) - seen)
    return {"novelty_ratio": new / total, "new_facts": new, "total": total}

def redundancy(rendered: RenderedOutput, seen_fact_ids: List[str]) -> Dict[str, float]:
    seen = set(seen_fact_ids)
    used = set(rendered.used_fact_ids)
    if not used:
        return {"redundancy_ratio": 0.0, "repeated": 0, "used": 0}
    rep = len(used & seen)
    return {"redundancy_ratio": rep / len(used), "repeated": rep, "used": len(used)}

def coverage(plan: ContentPlan) -> Dict[str, int]:
    return {
        "frames": len(plan.frame_outline),
        "must_facts": len(plan.must_include_fact_ids),
        "optional_facts": len(plan.optional_fact_ids),
        "avoid_facts": len(plan.avoid_fact_ids),
        "modules": len(plan.extended_modules)
    }
