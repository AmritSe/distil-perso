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

st.title("06 — R-LLM Realizer (stub)")

user = UserProfile(user_id="u_001", long_term_topics={"markets":0.7}, short_term_topics={"policy":0.9}, entity_affinity={}, tone="neutral_analytic")
knowledge = UserKnowledge(user_id="u_001", cluster_id="c_demo", seen_fact_ids=[])

stories = [normalize_article(a) for a in SAMPLE_ARTICLES]
story = st.selectbox("Pick story to render", stories, format_func=lambda x: x.title)

extractor = CLLMExtractorStub()
doc = extractor.extract(story.story_id, story.title, story.body, story.source, story.url, story.published_at, story.language)

plan = PlannerStub().make_plan(user, knowledge, doc.extraction.facts, doc.extraction.angles)
fact_map = {f.fact_id: f for f in doc.extraction.facts}

rendered = RealizerStub().render(plan, fact_map)

st.subheader("Swipe cards preview")
for c in rendered.cards:
    st.markdown(f"### Frame {c.frame}")
    for line in c.lines:
        st.write(line)

st.subheader("Rendered JSON")
st.json(rendered.model_dump())
