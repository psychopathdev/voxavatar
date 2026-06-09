"""Tests for the frame chunker and RMS helper."""

from __future__ import annotations

import pytest

from voxavatar.audio.frames import iter_chunks, rms
from voxavatar.types import AudioBuffer


def test_chunk_counts() -> None:
    # 1 second at 16kHz, 20ms frames -> 50 frames.
    buf = AudioBuffer(samples=(0,) * 16_000, sample_rate=16_000)
    frames = list(iter_chunks(buf, frame_ms=20))
    assert len(frames) == 50
    assert all(len(f.samples) == 320 for f in frames)


def test_chunk_last_frame_short() -> None:
    buf = AudioBuffer(samples=(0,) * 16_050, sample_rate=16_000)
    frames = list(iter_chunks(buf, frame_ms=20))
    assert len(frames[-1].samples) == 50


def test_chunk_rejects_bad_overlap() -> None:
    buf = AudioBuffer(samples=(0,) * 100, sample_rate=16_000)
    with pytest.raises(ValueError):
        list(iter_chunks(buf, frame_ms=20, overlap_ms=20))


def test_rms_silence_is_zero() -> None:
    assert rms((0, 0, 0)) == 0.0


def test_rms_full_scale_is_one() -> None:
    assert rms((32768, -32768)) == pytest.approx(1.0, abs=1e-4)
