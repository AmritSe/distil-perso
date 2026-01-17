from __future__ import annotations
import re, hashlib
from typing import List, Dict
from ..data_models import Story

def _key(title: str) -> str:
    t = title.lower()
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    # very simple heuristic: first 5 tokens
    tokens = t.split()[:5]
    return " ".join(tokens)

def assign_clusters(stories: List[Story]) -> Dict[str, str]:
    # returns story_id -> cluster_id
    mapping: Dict[str, str] = {}
    seen: Dict[str, str] = {}
    for s in stories:
        k = _key(s.title)
        if k not in seen:
            seen[k] = "c_" + hashlib.sha256(k.encode("utf-8")).hexdigest()[:12]
        mapping[s.story_id] = seen[k]
    return mapping
