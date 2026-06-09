"""Streaming pipeline: ASR -> LLM -> TTS -> visemes.

The pipeline is intentionally synchronous-iterator based rather than asyncio:
the reference backends are CPU-bound and deterministic, and a plain generator
is far easier to test. Real deployments wrap each stage in their own executor.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator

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
        self._on_event: Callable[[PipelineEvent], None] | None = None
        self.metrics: dict[str, int] = {"transcripts": 0, "chunks": 0, "audio": 0, "errors": 0}

    def on_event(self, callback: Callable[[PipelineEvent], None]) -> None:
        """Register a side-effect callback invoked for every emitted event.

        Handy for logging or metrics without having to wrap the iterator.
        """
        self._on_event = callback

    def cancel(self) -> None:
        """Request that the in-flight utterance stop (barge-in).

        ``run`` checks this between chunks and returns early; the underlying
        session is reset so the next ``run`` starts clean.
        """
        self._session.cancel_current_turn()

    def _publish(self, event: PipelineEvent) -> PipelineEvent:
        if isinstance(event, TranscriptEvent):
            self.metrics["transcripts"] += 1
        elif isinstance(event, ResponseChunkEvent):
            self.metrics["chunks"] += 1
        elif isinstance(event, AudioEvent):
            self.metrics["audio"] += 1
        elif isinstance(event, ErrorEvent):
            self.metrics["errors"] += 1
        if self._on_event is not None:
            self._on_event(event)
        return event

    def run(self, audio: AudioBuffer) -> Iterator[PipelineEvent]:
        """Process one user utterance, yielding events as they're produced."""
        transcript = self._asr.transcribe(audio)
        self._session.add_user(transcript)
        yield self._publish(TranscriptEvent(text=transcript))

        # Stream the LLM response through the segmenter so we can start TTS on
        # the first complete sentence without waiting for the full reply.
        segmenter = StreamSegmenter(first_strict=self.config.first_strict)
        response_parts: list[str] = []
        index = 0
        for token in self._llm.complete(transcript, self._session.history_pairs()):
            if self._session.is_cancelled():
                return
            for sentence in segmenter.feed(token):
                response_parts.append(sentence)
                yield from self._emit_chunk(sentence, index)
                index += 1
        for sentence in segmenter.flush():
            if self._session.is_cancelled():
                return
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
        yield self._publish(ResponseChunkEvent(text=sentence, index=index))
        try:
            audio = self._tts.synthesize(sentence, sample_rate=self.config.sample_rate)
            yield self._publish(AudioEvent(audio=audio, index=index))
            if self.config.emit_visemes:
                timeline = build_from_phonemes(g2p(sentence))
                yield self._publish(VisemeEvent(timeline=timeline, index=index))
        except Exception as exc:  # noqa: BLE001 - stage isolation is intentional
            yield self._publish(ErrorEvent(stage="tts", message=str(exc), index=index))
