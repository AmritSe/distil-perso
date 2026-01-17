from __future__ import annotations
import streamlit as st
from src.config import settings

st.set_page_config(page_title="News Personalization DS Sandbox", layout="wide")
st.sidebar.title("Modules")
st.sidebar.caption("Run other apps via: `streamlit run apps/<file>.py`")
from src.ingest.sample_data import SAMPLE_ARTICLES
from src.ingest.normalize import normalize_article
from src.clustering.simple import assign_clusters

st.title("01 — Ingest + Cluster (baseline)")

stories = [normalize_article(a) for a in SAMPLE_ARTICLES]
mapping = assign_clusters(stories)
for s in stories:
    s.cluster_id = mapping[s.story_id]

st.subheader("Stories")
st.dataframe([s.model_dump() for s in stories], use_container_width=True)

st.subheader("Cluster mapping")
st.json(mapping)

st.info("Next: run 02 to extract facts using the C-LLM stub.")
