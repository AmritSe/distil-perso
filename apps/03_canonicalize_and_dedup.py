from __future__ import annotations
import streamlit as st
from src.config import settings

st.set_page_config(page_title="News Personalization DS Sandbox", layout="wide")
st.sidebar.title("Modules")
st.sidebar.caption("Run other apps via: `streamlit run apps/<file>.py`")
from collections import defaultdict
from src.ingest.sample_data import SAMPLE_ARTICLES
from src.ingest.normalize import normalize_article
from src.extraction.c_llm import CLLMExtractorStub

st.title("03 — Canonicalize + Deduplicate Facts")

stories = [normalize_article(a) for a in SAMPLE_ARTICLES]
extractor = CLLMExtractorStub()

all_facts = []
by_fact_id = defaultdict(list)

for s in stories:
    doc = extractor.extract(s.story_id, s.title, s.body, s.source, s.url, s.published_at, s.language)
    for f in doc.extraction.facts:
        all_facts.append(f)
        by_fact_id[f.fact_id].append({"story_id": s.story_id, "fact_text": f.fact_text, "fact_key": f.fact_key})

st.subheader("All extracted facts")
st.dataframe([f.model_dump() for f in all_facts], use_container_width=True)

st.subheader("Grouped by fact_id (dedup view)")
st.json(by_fact_id)

st.success("If multiple stories map to the same fact_id, your canonicalization is working.")
