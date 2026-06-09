"""End-to-end pipeline tests with the deterministic reference providers."""

from __future__ import annotations

from voxavatar.pipeline.config import PipelineConfig
from voxavatar.pipeline.core import Pipeline
from voxavatar.pipeline.events import (
    AudioEvent,
    ResponseChunkEvent,
    TranscriptEvent,
    VisemeEvent,
)
from voxavatar.types import AudioBuffer


def _fake_mic() -> AudioBuffer:
    return AudioBuffer(samples=(0,) * 1_600, sample_rate=16_000)


def test_end_to_end_emits_all_event_types() -> None:
    pipeline = Pipeline()
    pipeline._asr._transcripts = ["how are you today"]  # noqa: SLF001
    events = list(pipeline.run(_fake_mic()))
    kinds = {type(e) for e in events}
    assert TranscriptEvent in kinds
    assert ResponseChunkEvent in kinds
    assert AudioEvent in kinds
    assert VisemeEvent in kinds


def test_metrics_are_counted() -> None:
    pipeline = Pipeline()
    pipeline._asr._transcripts = ["hello"]  # noqa: SLF001
    list(pipeline.run(_fake_mic()))
    assert pipeline.metrics["transcripts"] == 1
    assert pipeline.metrics["audio"] >= 1


def test_emit_visemes_can_be_disabled() -> None:
    pipeline = Pipeline(PipelineConfig(emit_visemes=False))
    pipeline._asr._transcripts = ["hello"]  # noqa: SLF001
    events = list(pipeline.run(_fake_mic()))
    assert not any(isinstance(e, VisemeEvent) for e in events)


def test_on_event_callback_fires() -> None:
    pipeline = Pipeline()
    pipeline._asr._transcripts = ["hello"]  # noqa: SLF001
    seen: list[object] = []
    pipeline.on_event(seen.append)
    consumed = list(pipeline.run(_fake_mic()))
    assert len(seen) == len(consumed)


def test_cancel_stops_after_first_chunk() -> None:
    pipeline = Pipeline()
    pipeline._asr._transcripts = ["one. two. three. four."]  # noqa: SLF001
    events: list[object] = []
    for ev in pipeline.run(_fake_mic()):
        events.append(ev)
        if isinstance(ev, AudioEvent):
            pipeline.cancel()  # barge-in after the first audio chunk
    chunks = [e for e in events if isinstance(e, ResponseChunkEvent)]
    assert len(chunks) == 1

