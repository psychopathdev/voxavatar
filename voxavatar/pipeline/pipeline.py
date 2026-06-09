"""Streaming pipeline: ASR -> LLM -> TTS -> visemes.

The pipeline is intentionally synchronous-iterator based rather than asyncio:
the reference backends are CPU-bound and deterministic, and a plain generator
is far easier to test. Real deployments wrap each stage in their own executor.
"""

from __future__ import annotations

from collections.abc import Iterator

from voxavatar.pipeline.config import PipelineConfig
from voxavatar.pipeline.events import PipelineEvent, TranscriptEvent
from voxavatar.providers.registry import get
from voxavatar.types import AudioBuffer


class Pipeline:
    """Wires providers together according to a :class:`PipelineConfig`."""

    def __init__(self, config: PipelineConfig | None = None) -> None:
        self.config = config or PipelineConfig()
        self._asr = get(self.config.asr)()
        self._llm = get(self.config.llm)()
        self._tts = get(self.config.tts)()

    def run(self, audio: AudioBuffer) -> Iterator[PipelineEvent]:
        """Process one user utterance, yielding events as they're produced."""
        transcript = self._asr.transcribe(audio)
        yield TranscriptEvent(text=transcript)
