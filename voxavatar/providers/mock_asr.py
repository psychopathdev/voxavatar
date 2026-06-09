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

    def __init__(self, transcript: str | list[str] = "hello") -> None:
        if isinstance(transcript, str):
            self._transcripts: list[str] = [transcript]
        else:
            self._transcripts = list(transcript)
        self._idx = 0

    def transcribe(self, audio: AudioBuffer) -> str:
        del audio  # unused; this is a fake backend
        out = self._transcripts[self._idx % len(self._transcripts)]
        self._idx += 1
        return out
