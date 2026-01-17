from __future__ import annotations
import hashlib
from typing import Dict
from ..data_models import Story

def make_story_id(source: str, url: str) -> str:
    key = f"{source}|{url}".encode("utf-8")
    return "s_" + hashlib.sha256(key).hexdigest()[:16]

def normalize_article(article: Dict) -> Story:
    story_id = make_story_id(article["source"], article["url"])
    return Story(
        story_id=story_id,
        title=article["title"].strip(),
        body=article["body"].strip(),
        source=article["source"],
        url=article["url"],
        published_at=article["published_at"],
        language=article.get("language","en"),
        topic_tags=list(article.get("topic_tags", [])),
    )
