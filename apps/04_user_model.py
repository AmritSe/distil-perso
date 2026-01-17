from __future__ import annotations
import streamlit as st
from src.config import settings

st.set_page_config(page_title="News Personalization DS Sandbox", layout="wide")
st.sidebar.title("Modules")
st.sidebar.caption("Run other apps via: `streamlit run apps/<file>.py`")
from src.data_models import UserProfile, UserKnowledge
from src.user.model import update_topic_prefs, mark_seen_facts
from src.ingest.sample_data import SAMPLE_ARTICLES
from src.ingest.normalize import normalize_article
from src.extraction.c_llm import CLLMExtractorStub
from src.clustering.simple import assign_clusters

st.title("04 — User Model (prefs + knowledge)")

user = UserProfile(user_id="u_001", long_term_topics={"markets":0.2}, short_term_topics={}, entity_affinity={})
st.write("Initial user profile:", user.model_dump())

stories = [normalize_article(a) for a in SAMPLE_ARTICLES]
mapping = assign_clusters(stories)
for s in stories:
    s.cluster_id = mapping[s.story_id]

story = st.selectbox("Simulate reading a story", stories, format_func=lambda x: x.title)
user = update_topic_prefs(user, story.topic_tags, alpha=0.25)

extractor = CLLMExtractorStub()
doc = extractor.extract(story.story_id, story.title, story.body, story.source, story.url, story.published_at, story.language)
fact_ids = [f.fact_id for f in doc.extraction.facts]

knowledge = UserKnowledge(user_id=user.user_id, cluster_id=story.cluster_id or "c_unknown", seen_fact_ids=[])
knowledge = mark_seen_facts(knowledge, fact_ids)

st.subheader("Updated user profile")
st.json(user.model_dump())

st.subheader("User knowledge for this cluster")
st.json(knowledge.model_dump())

st.caption("This is where you'll later add probabilistic memory (P(know)).")
