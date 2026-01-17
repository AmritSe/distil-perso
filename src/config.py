from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    data_dir: str = os.getenv("DATA_DIR", "data")
    artifacts_dir: str = os.getenv("ARTIFACTS_DIR", "artifacts")

    # Optional API keys
    eventregistry_api_key: str | None = os.getenv("EVENTREGISTRY_API_KEY")
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")

    model_cllm: str = os.getenv("MODEL_CLLM", "stub-c-llm")
    model_pllm: str = os.getenv("MODEL_PLLM", "stub-p-llm")
    model_rllm: str = os.getenv("MODEL_RLLM", "stub-r-llm")

settings = Settings()
