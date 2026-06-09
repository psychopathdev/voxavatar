"""Tests for the WAV reader/writer."""

from __future__ import annotations

import wave
from pathlib import Path

import pytest

from voxavatar.audio.wav import read_wav, write_wav
from voxavatar.exceptions import AudioFormatError
from voxavatar.types import AudioBuffer


def test_roundtrip_pcm16(tmp_path: Path) -> None:
    buf = AudioBuffer(samples=(0, 1000, -1000, 32767, -32768), sample_rate=16_000)
    path = str(tmp_path / "rt.wav")
    write_wav(path, buf)
    back = read_wav(path)
    assert back.sample_rate == 16_000
    assert back.samples == buf.samples


def test_rejects_stereo(tmp_path: Path) -> None:
    path = str(tmp_path / "stereo.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(16_000)
        w.writeframes(b"\x00\x00\x00\x00")
    with pytest.raises(AudioFormatError):
        read_wav(path)


def test_rejects_8bit(tmp_path: Path) -> None:
    path = str(tmp_path / "eight.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(1)  # 8-bit, not the PCM16 we require
        w.setframerate(16_000)
        w.writeframes(b"\x80\x80")
    with pytest.raises(AudioFormatError, match="16-bit"):
        read_wav(path)


def test_write_clamps_out_of_range(tmp_path: Path) -> None:
    path = str(tmp_path / "clip.wav")
    write_wav(path, AudioBuffer(samples=(40_000, -40_000), sample_rate=16_000))
    assert read_wav(path).samples == (32767, -32768)
