from __future__ import annotations
from typing import Any, Dict, Optional

class LLMProvider:
    def generate_json(self, prompt: str, schema: Optional[dict] = None, temperature: float = 0.2) -> Dict[str, Any]:
        raise NotImplementedError

class StubProvider(LLMProvider):
    def generate_json(self, prompt: str, schema: Optional[dict] = None, temperature: float = 0.2) -> Dict[str, Any]:
        # For this base project, most logic is implemented without external LLM calls.
        return {"stub": True, "note": "Implement a real provider in src/llm/providers.py"}
