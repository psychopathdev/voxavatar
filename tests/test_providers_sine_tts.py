"""Tests for the SineTTS reference provider."""

from __future__ import annotations

from voxavatar.providers.sine_tts import SineTTS


def test_output_sample_rate_matches_request() -> None:
    tts = SineTTS()
    buf = tts.synthesize("hello", sample_rate=8_000)
    assert buf.sample_rate == 8_000


def test_longer_text_makes_longer_audio() -> None:
    tts = SineTTS()
    short = tts.synthesize("hi")
    long = tts.synthesize("hello there everyone")
    assert long.duration_s > short.duration_s


def test_empty_text_is_empty_audio() -> None:
    tts = SineTTS()
    assert tts.synthesize("").samples == ()
