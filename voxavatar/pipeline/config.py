"""Pipeline runtime configuration."""

from __future__ import annotations

from dataclasses import dataclass, fields
from typing import Any


@dataclass(frozen=True)
class PipelineConfig:
    """Names of the providers and a few knobs the pipeline reads at runtime."""

    asr: str = "mock_asr"
    llm: str = "echo_llm"
    tts: str = "sine_tts"
    sample_rate: int = 16_000
    first_strict: bool = True
    emit_visemes: bool = True

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PipelineConfig:
        """Build a config from a plain dict, ignoring unknown keys."""
        known = {f.name for f in fields(cls)}
        return cls(**{k: v for k, v in data.items() if k in known})
