"""Shared pytest fixtures."""

from __future__ import annotations

import math

import pytest

from voxavatar.types import AudioBuffer

SAMPLE_RATE = 16_000


@pytest.fixture
def tone() -> AudioBuffer:
    """Half a second of a 440 Hz tone — reads as speech to the energy VAD."""
    n = SAMPLE_RATE // 2
    samples = tuple(int(20_000 * math.sin(2 * math.pi * 440 * i / SAMPLE_RATE)) for i in range(n))
    return AudioBuffer(samples=samples, sample_rate=SAMPLE_RATE)


@pytest.fixture
def silence() -> AudioBuffer:
    """Half a second of silence."""
    return AudioBuffer(samples=(0,) * (SAMPLE_RATE // 2), sample_rate=SAMPLE_RATE)
