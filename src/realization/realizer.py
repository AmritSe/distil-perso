from __future__ import annotations
from typing import List, Dict
from ..data_models import Fact
from ..planning.plan import ContentPlan
from .renderer import RenderedOutput, Card

class RealizerStub:
    def render(self, plan: ContentPlan, fact_map: Dict[str, Fact]) -> RenderedOutput:
        cards: List[Card] = []
        used: List[str] = []

        for outline in plan.frame_outline:
            lines = []
            for fid in outline.facts:
                if fid in fact_map:
                    f = fact_map[fid]
                    # very simple line shaping
                    lines.append(f.fact_text)
                    used.append(fid)
            if not lines:
                # connector line depending on intent
                if outline.intent == "what_to_watch_next":
                    lines = ["What to watch next:", "More updates expected soon."]
                else:
                    lines = [outline.intent.replace("_"," ").capitalize() + "."]
            cards.append(Card(frame=outline.frame, lines=lines[:3]))

        extended = {"timeline": [], "background": [], "faq": []}
        return RenderedOutput(cards=cards, extended_summary=extended, used_fact_ids=sorted(set(used)), citations=[])
