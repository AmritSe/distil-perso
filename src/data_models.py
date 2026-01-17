from __future__ import annotations
from typing import Literal, Optional, List, Dict, Any
from pydantic import BaseModel, Field

SpanUnit = Literal["char"]

class Span(BaseModel):
    start: int
    end: int
    confidence: float = 0.9

class DocIndex(BaseModel):
    text_sha256: str
    span_unit: SpanUnit = "char"
    notes: str = "Offsets are 0-based, end-exclusive."

EntityType = Literal["PERSON","ORG","GPE","LOC","PRODUCT","LAW","EVENT","OTHER"]

class Entity(BaseModel):
    entity_id: str
    name: str
    type: EntityType
    aliases: List[str] = Field(default_factory=list)
    roles: List[str] = Field(default_factory=list)
    salience: float = 0.0
    grounding: List[Span] = Field(default_factory=list)

FactType = Literal[
    "BACKGROUND","UPDATE","STATISTIC","DECISION","INCIDENT","MARKET_MOVE",
    "FORECAST","EXPLANATION","OTHER"
]
Polarity = Literal["AFFIRM","DENY","UNCLEAR"]

class SourceAttribution(BaseModel):
    attributed_to: Optional[str] = None         # entity_id
    attribution_type: Literal[
        "REPORTED_BY_OUTLET","SAID_BY","DOCUMENT","DATA","ANALYST","OFFICIAL"
    ] = "REPORTED_BY_OUTLET"
    attribution_span: Optional[Span] = None

class CanonicalFact(BaseModel):
    subject: str
    predicate: str
    object: str
    qualifiers: Dict[str, Optional[str]] = Field(default_factory=dict)

class Fact(BaseModel):
    fact_key: str
    fact_id: str
    canonical: CanonicalFact
    fact_text: str
    type: FactType = "OTHER"
    polarity: Polarity = "AFFIRM"
    salience: float = 0.0
    novelty_hint: Literal["HIGH","MED","LOW"] = "MED"
    entities: List[str] = Field(default_factory=list)  # entity_id list
    topic_tags: List[str] = Field(default_factory=list)
    grounding: List[Span] = Field(default_factory=list)
    source_attribution: SourceAttribution = Field(default_factory=SourceAttribution)

class Claim(BaseModel):
    claim_id: str
    speaker: str
    claim_text: str
    stance: Literal["ASSERT","DENY","QUESTION","PREDICT"] = "ASSERT"
    about_fact_ids: List[str] = Field(default_factory=list)
    time: Optional[str] = None
    grounding: List[Span] = Field(default_factory=list)

class TimelineEvent(BaseModel):
    event_id: str
    time: str
    event_text: str
    related_fact_ids: List[str] = Field(default_factory=list)
    entities: List[str] = Field(default_factory=list)
    grounding: List[Span] = Field(default_factory=list)

class Angle(BaseModel):
    angle_id: str
    label: Literal[
        "ECONOMIC_IMPACT","POLICY_PROCESS","HUMAN_IMPACT","SECURITY","TECH",
        "LEGAL","CLIMATE","LOCAL_IMPACT","MARKETS","OTHER"
    ] = "OTHER"
    description: str
    supporting_fact_ids: List[str] = Field(default_factory=list)
    who_cares: List[str] = Field(default_factory=list)

UncertaintyType = Literal[
    "DISPUTED","UNCONFIRMED","CONFLICTING_REPORTS","ESTIMATE_RANGE",
    "CAUSAL_UNCERTAINTY","MISSING_CONTEXT"
]

class Uncertainty(BaseModel):
    uncertainty_id: str
    type: UncertaintyType
    summary: str
    related_fact_ids: List[str] = Field(default_factory=list)
    grounding: List[Span] = Field(default_factory=list)
    severity: Literal["LOW","MED","HIGH"] = "LOW"

class Quote(BaseModel):
    quote_id: str
    speaker: Optional[str] = None
    text: str
    grounding: List[Span] = Field(default_factory=list)

class DocumentMeta(BaseModel):
    doc_id: str
    source: str
    url: str
    title: str
    published_at: str
    language: str = "en"
    author: Optional[str] = None

class Extraction(BaseModel):
    summary_lede: str = ""
    entities: List[Entity] = Field(default_factory=list)
    facts: List[Fact] = Field(default_factory=list)
    claims: List[Claim] = Field(default_factory=list)
    timeline_events: List[TimelineEvent] = Field(default_factory=list)
    angles: List[Angle] = Field(default_factory=list)
    uncertainties: List[Uncertainty] = Field(default_factory=list)
    quotes: List[Quote] = Field(default_factory=list)
    doc_spans_index: DocIndex

class ExtractedDoc(BaseModel):
    schema_version: str = "1.0"
    doc: DocumentMeta
    extraction: Extraction

class Story(BaseModel):
    story_id: str
    title: str
    body: str
    source: str
    url: str
    published_at: str
    language: str = "en"
    topic_tags: List[str] = Field(default_factory=list)
    cluster_id: Optional[str] = None

class ClusterState(BaseModel):
    cluster_id: str
    headline: str
    updated_at: str
    story_ids: List[str] = Field(default_factory=list)
    fact_ids: List[str] = Field(default_factory=list)

class UserProfile(BaseModel):
    user_id: str
    long_term_topics: Dict[str, float] = Field(default_factory=dict)
    short_term_topics: Dict[str, float] = Field(default_factory=dict)
    entity_affinity: Dict[str, float] = Field(default_factory=dict)
    reading_level: Literal["simple","intermediate","advanced"] = "intermediate"
    tone: Literal["neutral_analytic","casual","witty"] = "neutral_analytic"

class UserKnowledge(BaseModel):
    user_id: str
    cluster_id: str
    last_seen_at: Optional[str] = None
    seen_fact_ids: List[str] = Field(default_factory=list)
