from __future__ import annotations
import hashlib, uuid
from typing import List
from ..data_models import (
    ExtractedDoc, DocumentMeta, Extraction, DocIndex, Entity, Fact, CanonicalFact, Span,
    Uncertainty, Angle, SourceAttribution
)
from .canonicalize import build_fact_key, fact_id_from_key

def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

class CLLMExtractorStub:
    """A deterministic, offline stub.

    It creates a few facts by simple pattern heuristics so you can test the rest of the pipeline.
    Replace with a real provider later.
    """

    def extract(self, doc_id: str, title: str, body: str, source: str, url: str, published_at: str, language: str = "en") -> ExtractedDoc:
        text = title + "\n\n" + body
        idx = DocIndex(text_sha256=sha256_text(text))

        # naive entities
        entities: List[Entity] = []
        if "European Union" in text or "EU" in text:
            entities.append(Entity(
                entity_id="e_eu",
                name="European Union",
                type="ORG",
                aliases=["EU"],
                roles=["regulator"],
                salience=0.9,
                grounding=[Span(start=text.find("EU") if "EU" in text else text.find("European Union"),
                               end=(text.find("EU")+2) if "EU" in text else (text.find("European Union")+14),
                               confidence=0.9)]
            ))

        facts: List[Fact] = []
        # heuristic facts
        if "announced" in body.lower() and ("sanctions" in body.lower() or "sanction" in body.lower()):
            subj = "European Union"
            pred = "announced"
            obj = "a sanctions package"
            qualifiers = {"time": published_at[:10], "location": None, "quantity": None, "units": None, "scope": None}
            fact_key = build_fact_key(subj, pred, obj, qualifiers, "AFFIRM")
            fid = fact_id_from_key(fact_key)
            start = body.lower().find("announced")
            end = min(len(body), start + 120) if start >= 0 else min(len(body), 120)
            facts.append(Fact(
                fact_key=fact_key,
                fact_id=fid,
                canonical=CanonicalFact(subject=subj, predicate=pred, object=obj, qualifiers=qualifiers),
                fact_text=f"{subj} {pred} {obj}.",
                type="UPDATE",
                polarity="AFFIRM",
                salience=0.85,
                novelty_hint="HIGH",
                entities=[e.entity_id for e in entities],
                topic_tags=[],
                grounding=[Span(start=len(title)+2+start, end=len(title)+2+end, confidence=0.8)],
                source_attribution=SourceAttribution(attributed_to=None, attribution_type="REPORTED_BY_OUTLET", attribution_span=None)
            ))

        uncertainties: List[Uncertainty] = []
        if "reportedly" in body.lower() or "could not be independently confirmed" in body.lower():
            uncertainties.append(Uncertainty(
                uncertainty_id="u_" + uuid.uuid4().hex[:12],
                type="UNCONFIRMED",
                summary="The report contains unconfirmed information.",
                related_fact_ids=[f.fact_id for f in facts],
                grounding=[Span(start=0, end=min(len(text), 200), confidence=0.5)],
                severity="MED"
            ))

        angles: List[Angle] = []
        if "markets" in body.lower():
            angles.append(Angle(
                angle_id="a_" + uuid.uuid4().hex[:10],
                label="MARKETS",
                description="Emphasize market reaction and economic implications.",
                supporting_fact_ids=[f.fact_id for f in facts],
                who_cares=["investors", "business leaders"]
            ))

        extraction = Extraction(
            summary_lede=title,
            entities=entities,
            facts=facts,
            claims=[],
            timeline_events=[],
            angles=angles,
            uncertainties=uncertainties,
            quotes=[],
            doc_spans_index=idx
        )

        doc = DocumentMeta(
            doc_id=doc_id,
            source=source,
            url=url,
            title=title,
            published_at=published_at,
            language=language,
            author=None
        )
        return ExtractedDoc(doc=doc, extraction=extraction)
