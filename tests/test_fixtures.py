"""Tests that exercise the fixtures in conftest.py against the VAD."""

from __future__ import annotations

from voxavatar.audio.vad import is_speech
from voxavatar.types import AudioBuffer


def test_tone_fixture_reads_as_speech(tone: AudioBuffer) -> None:
    assert is_speech(tone) is True


def test_silence_fixture_is_quiet(silence: AudioBuffer) -> None:
    assert is_speech(silence) is False
