from __future__ import annotations
from typing import Dict, List
from datetime import datetime, timezone
from ..data_models import UserProfile, UserKnowledge

def update_topic_prefs(profile: UserProfile, story_topics: List[str], alpha: float = 0.2) -> UserProfile:
    # simple exponential update
    lt = dict(profile.long_term_topics)
    for t in story_topics:
        lt[t] = (1 - alpha) * lt.get(t, 0.0) + alpha * 1.0
    # small decay for others
    for k in list(lt.keys()):
        if k not in story_topics:
            lt[k] = (1 - alpha) * lt[k]
    profile.long_term_topics = lt
    return profile

def mark_seen_facts(knowledge: UserKnowledge, fact_ids: List[str]) -> UserKnowledge:
    seen = set(knowledge.seen_fact_ids)
    for fid in fact_ids:
        seen.add(fid)
    knowledge.seen_fact_ids = sorted(seen)
    knowledge.last_seen_at = datetime.now(timezone.utc).isoformat().replace("+00:00","Z")
    return knowledge
