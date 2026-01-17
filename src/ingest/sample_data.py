from __future__ import annotations
from datetime import datetime, timezone

SAMPLE_ARTICLES = [
    {
        "title": "EU announces new sanctions package targeting shipping networks",
        "body": (
            "The European Union announced a new package of sanctions on Friday, targeting shipping "
            "networks and financial intermediaries. Officials said the measures aim to curb "
            "sanctions evasion. Markets were little changed, while analysts warned of longer-term "
            "disruptions to energy logistics."
        ),
        "source": "SampleWire",
        "url": "https://example.com/eu-sanctions-1",
        "published_at": "2025-12-20T10:00:00Z",
        "language": "en",
        "topic_tags": ["policy", "markets", "geopolitics"],
    },
    {
        "title": "Energy firms assess impact as EU sanctions expand",
        "body": (
            "Energy firms are assessing the impact after the EU expanded sanctions this week. "
            "The new measures include restrictions on insurance for certain cargoes. "
            "A spokesperson said the package was designed to tighten enforcement."
        ),
        "source": "SampleWire",
        "url": "https://example.com/eu-sanctions-2",
        "published_at": "2025-12-22T08:30:00Z",
        "language": "en",
        "topic_tags": ["energy", "markets", "policy"],
    },
    {
        "title": "Court hears arguments in major tech antitrust case",
        "body": (
            "A federal court heard arguments on Monday in a major antitrust case involving "
            "a large technology company. Regulators argued the firm used bundling practices "
            "to limit competition. The company denied wrongdoing."
        ),
        "source": "SampleWire",
        "url": "https://example.com/antitrust-1",
        "published_at": "2025-12-22T12:00:00Z",
        "language": "en",
        "topic_tags": ["legal", "tech", "policy"],
    },
]
