from __future__ import annotations
from typing import List, Set
from ..data_models import ClusterState, UserKnowledge

def compute_delta(cluster_fact_ids: List[str], user: UserKnowledge) -> dict:
    cluster_set: Set[str] = set(cluster_fact_ids)
    seen: Set[str] = set(user.seen_fact_ids)
    new = list(cluster_set - seen)
    old = list(cluster_set & seen)
    return {"new_fact_ids": new, "seen_fact_ids": old, "new_count": len(new), "seen_count": len(old)}
