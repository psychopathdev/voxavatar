"""Tests for the energy VAD."""

from __future__ import annotations

import math

from voxavatar.audio.vad import VADConfig, is_speech, iter_segments, record_speech
from voxavatar.types import AudioBuffer

SR = 16_000


def _tone(n: int, freq: float = 440.0, amp: int = 20_000) -> tuple[int, ...]:
    return tuple(int(amp * math.sin(2 * math.pi * freq * i / SR)) for i in range(n))


def _silence(n: int) -> tuple[int, ...]:
    return (0,) * n


def test_detects_single_segment() -> None:
    buf = AudioBuffer(_silence(SR // 2) + _tone(SR // 2) + _silence(SR // 2), SR)
    segments = list(iter_segments(buf))
    assert len(segments) == 1
    assert segments[0].start_s == 0.5
    assert segments[0].end_s == 1.0


def test_is_speech_true_on_tone() -> None:
    assert is_speech(AudioBuffer(_tone(SR), SR)) is True


def test_is_speech_false_on_silence() -> None:
    assert is_speech(AudioBuffer(_silence(SR), SR)) is False


def test_record_speech_trims_silence() -> None:
    buf = AudioBuffer(_silence(SR // 2) + _tone(SR // 2) + _silence(SR // 2), SR)
    trimmed = record_speech(buf)
    assert 0.4 < trimmed.duration_s < 0.6


def test_custom_threshold() -> None:
    quiet = AudioBuffer(_tone(SR, amp=500), SR)
    assert is_speech(quiet, VADConfig(threshold=0.5)) is False
