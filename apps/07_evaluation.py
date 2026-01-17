from __future__ import annotations
import streamlit as st
from src.config import settings

st.set_page_config(page_title="News Personalization DS Sandbox", layout="wide")
st.sidebar.title("Modules")
st.sidebar.caption("Run other apps via: `streamlit run apps/<file>.py`")
from src.data_models import UserProfile, UserKnowledge
from src.ingest.sample_data import SAMPLE_ARTICLES
from src.ingest.normalize import normalize_article
from src.extraction.c_llm import CLLMExtractorStub
from src.planning.planner import PlannerStub
from src.realization.realizer import RealizerStub
from src.eval.metrics import novelty, redundancy, coverage

st.title("07 — Evaluation Playground")

user = UserProfile(user_id="u_001", long_term_topics={"markets":0.7}, short_term_topics={"policy":0.9}, entity_affinity={}, tone="neutral_analytic")
stories = [normalize_article(a) for a in SAMPLE_ARTICLES]
story = st.selectbox("Pick story", stories, format_func=lambda x: x.title)

extractor = CLLMExtractorStub()
doc = extractor.extract(story.story_id, story.title, story.body, story.source, story.url, story.published_at, story.language)

# Simulate user has seen the first extracted fact (if any)
seen = [doc.extraction.facts[0].fact_id] if doc.extraction.facts else []
knowledge = UserKnowledge(user_id="u_001", cluster_id="c_demo", seen_fact_ids=seen)

plan = PlannerStub().make_plan(user, knowledge, doc.extraction.facts, doc.extraction.angles)
rendered = RealizerStub().render(plan, {f.fact_id: f for f in doc.extraction.facts})

st.subheader("Metrics")
st.json({
    "coverage": coverage(plan),
    "novelty": novelty(plan, knowledge.seen_fact_ids),
    "redundancy": redundancy(rendered, knowledge.seen_fact_ids),
})

st.caption("Add faithfulness checks by verifying rendered sentences map to used_fact_ids + grounding spans.")
