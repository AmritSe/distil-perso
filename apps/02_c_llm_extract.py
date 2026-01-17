from __future__ import annotations
import streamlit as st
from src.config import settings

st.set_page_config(page_title="News Personalization DS Sandbox", layout="wide")
st.sidebar.title("Modules")
st.sidebar.caption("Run other apps via: `streamlit run apps/<file>.py`")
from src.ingest.sample_data import SAMPLE_ARTICLES
from src.ingest.normalize import normalize_article
from src.extraction.c_llm import CLLMExtractorStub

st.title("02 — C-LLM Extraction (stub + schema)")

stories = [normalize_article(a) for a in SAMPLE_ARTICLES]
story = st.selectbox("Pick a story", stories, format_func=lambda x: x.title)

extractor = CLLMExtractorStub()
doc = extractor.extract(
    doc_id=story.story_id,
    title=story.title,
    body=story.body,
    source=story.source,
    url=story.url,
    published_at=story.published_at,
    language=story.language
)

st.subheader("Extracted JSON")
st.json(doc.model_dump())

st.caption("Tip: Replace the stub with a real provider in src/extraction/c_llm.py.")
