"""Run the full ASR -> LLM -> TTS -> viseme pipeline on a synthetic utterance.

Run with:  python main.py
"""

from __future__ import annotations

from voxavatar import Pipeline, PipelineConfig
from voxavatar.pipeline.events import (
    AudioEvent,
    ResponseChunkEvent,
    TranscriptEvent,
    VisemeEvent,
)
from voxavatar.types import AudioBuffer


def main() -> None:
    # A real app feeds microphone audio here; we fake one second of silence and
    # rely on mock_asr to return a fixed transcript.
    config = PipelineConfig(asr="mock_asr", llm="echo_llm", tts="sine_tts")
    pipeline = Pipeline(config)
    # Give the mock ASR something interesting to "hear".
    pipeline._asr._transcripts = ["tell me about the weather today"]  # noqa: SLF001

    fake_mic = AudioBuffer(samples=(0,) * 16_000, sample_rate=16_000)
    for event in pipeline.run(fake_mic):
        if isinstance(event, TranscriptEvent):
            print(f"[asr]      {event.text}")
        elif isinstance(event, ResponseChunkEvent):
            print(f"[llm  #{event.index}] {event.text}")
        elif isinstance(event, AudioEvent):
            print(f"[tts  #{event.index}] {event.audio.duration_s:.2f}s of audio")
        elif isinstance(event, VisemeEvent):
            print(f"[viseme #{event.index}] {len(event.timeline.visemes)} mouth shapes")


if __name__ == "__main__":
    main()
