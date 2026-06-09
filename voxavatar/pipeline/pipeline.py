"""Streaming pipeline: ASR -> LLM -> TTS -> visemes.

The pipeline is intentionally synchronous-iterator based rather than asyncio:
the reference backends are CPU-bound and deterministic, and a plain generator
is far easier to test. Real deployments wrap each stage in their own executor.
"""

from __future__ import annotations

from collections.abc import Iterator

from voxavatar.dialogue.segmenter import StreamSegmenter
from voxavatar.dialogue.session import Session
from voxavatar.phonemes.g2p import g2p
from voxavatar.pipeline.config import PipelineConfig
from voxavatar.pipeline.events import (
    AudioEvent,
    ErrorEvent,
    PipelineEvent,
    ResponseChunkEvent,
    TranscriptEvent,
    VisemeEvent,
)
from voxavatar.providers.registry import get
from voxavatar.types import AudioBuffer
from voxavatar.visemes.timeline import build_from_phonemes


class Pipeline:
    """Wires providers together according to a :class:`PipelineConfig`."""

    def __init__(self, config: PipelineConfig | None = None) -> None:
        self.config = config or PipelineConfig()
        self._asr = get(self.config.asr)()
        self._llm = get(self.config.llm)()
        self._tts = get(self.config.tts)()
        self._session = Session()

    def run(self, audio: AudioBuffer) -> Iterator[PipelineEvent]:
        """Process one user utterance, yielding events as they're produced."""
        transcript = self._asr.transcribe(audio)
        self._session.add_user(transcript)
        yield TranscriptEvent(text=transcript)

        # Stream the LLM response through the segmenter so we can start TTS on
        # the first complete sentence without waiting for the full reply.
        segmenter = StreamSegmenter(first_strict=self.config.first_strict)
        response_parts: list[str] = []
        index = 0
        for token in self._llm.complete(transcript, self._session.history_pairs()):
            for sentence in segmenter.feed(token):
                response_parts.append(sentence)
                yield from self._emit_chunk(sentence, index)
                index += 1
        for sentence in segmenter.flush():
            response_parts.append(sentence)
            yield from self._emit_chunk(sentence, index)
            index += 1
        self._session.set_assistant(" ".join(response_parts))

    def _emit_chunk(self, sentence: str, index: int) -> Iterator[PipelineEvent]:
        """Emit the response/audio/viseme events for one sentence.

        TTS / viseme failures for a single chunk are isolated: we log via an
        :class:`ErrorEvent` and continue with the next chunk rather than
        tearing down the whole utterance.
        """
        yield ResponseChunkEvent(text=sentence, index=index)
        try:
            audio = self._tts.synthesize(sentence, sample_rate=self.config.sample_rate)
            yield AudioEvent(audio=audio, index=index)
            if self.config.emit_visemes:
                timeline = build_from_phonemes(g2p(sentence))
                yield VisemeEvent(timeline=timeline, index=index)
        except Exception as exc:  # noqa: BLE001 - stage isolation is intentional
            yield ErrorEvent(stage="tts", message=str(exc), index=index)
