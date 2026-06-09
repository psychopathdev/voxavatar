"""``MockASR`` — a deterministic ASR backend for tests and demos.

Always returns the configured transcript, regardless of the input audio.
Useful as a stand-in when you want to exercise the pipeline offline.
"""

from __future__ import annotations

from voxavatar.providers.registry import register
from voxavatar.types import AudioBuffer


@register("mock_asr")
class MockASR:
    name = "mock_asr"

    def __init__(self, transcript: str = "hello") -> None:
        self.transcript = transcript

    def transcribe(self, audio: AudioBuffer) -> str:
        del audio  # unused; this is a fake backend
        return self.transcript
