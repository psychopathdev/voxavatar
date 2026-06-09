"""Tests for the linear resampler."""

from __future__ import annotations

from voxavatar.audio.resample import resample
from voxavatar.types import AudioBuffer


def test_identity_returns_same_object() -> None:
    buf = AudioBuffer(samples=(1, 2, 3), sample_rate=16_000)
    assert resample(buf, 16_000) is buf


def test_downsample_halves_length() -> None:
    buf = AudioBuffer(samples=tuple(range(100)), sample_rate=16_000)
    out = resample(buf, 8_000)
    assert out.sample_rate == 8_000
    assert abs(len(out.samples) - 50) <= 1


def test_upsample_doubles_length() -> None:
    buf = AudioBuffer(samples=tuple(range(50)), sample_rate=8_000)
    out = resample(buf, 16_000)
    assert out.sample_rate == 16_000
    assert abs(len(out.samples) - 100) <= 1
