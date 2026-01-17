from __future__ import annotations
import re, hashlib
from dataclasses import dataclass
from typing import Optional, Dict, Tuple

_ALIAS = {
    "eu": "european union",
    "u.s.": "united states",
    "us": "united states",
    "un": "united nations",
}

def norm_text(s: str) -> str:
    s = s.strip().lower()
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s)
    # keep hyphens, remove most punctuation
    s = re.sub(r"[^a-z0-9\s\-\$%\.]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def norm_entity(name: str) -> str:
    n = norm_text(name)
    return _ALIAS.get(n, n)

def norm_time(t: Optional[str]) -> Optional[str]:
    if not t:
        return None
    return t.strip()

def norm_qty(q: Optional[str]) -> Optional[str]:
    if not q:
        return None
    return norm_text(q)

def build_fact_key(subject: str, predicate: str, obj: str, qualifiers: Dict[str, Optional[str]], polarity: str) -> str:
    subj = norm_entity(subject)
    pred = norm_text(predicate)
    objn = norm_text(obj)
    time = norm_time(qualifiers.get("time"))
    loc = norm_text(qualifiers.get("location") or "") or None
    qty = norm_qty(qualifiers.get("quantity"))
    units = norm_text(qualifiers.get("units") or "") or None
    scope = norm_text(qualifiers.get("scope") or "") or None

    parts = [
        f"SUBJECT={subj}",
        f"PREDICATE={pred}",
        f"OBJECT={objn}",
        f"TIME={time or ''}",
        f"LOCATION={loc or ''}",
        f"QTY={qty or ''}",
        f"UNITS={units or ''}",
        f"SCOPE={scope or ''}",
        f"POLARITY={polarity}",
    ]
    return "|".join(parts)

def fact_id_from_key(fact_key: str) -> str:
    h = hashlib.sha256(fact_key.encode("utf-8")).hexdigest()
    return "f_" + h[:20]
