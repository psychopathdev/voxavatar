"""Stdlib-only WAV reader/writer for mono PCM16."""

from __future__ import annotations

import wave

from voxavatar.types import AudioBuffer


def read_wav(path: str) -> AudioBuffer:
    """Read a mono PCM16 WAV file and return an :class:`AudioBuffer`."""
    with wave.open(path, "rb") as w:
        if w.getnchannels() != 1:
            raise ValueError("only mono WAV files are supported")
        if w.getsampwidth() != 2:
            raise ValueError("only 16-bit WAV files are supported")
        n = w.getnframes()
        raw = w.readframes(n)
        samples = tuple(
            int.from_bytes(raw[i : i + 2], "little", signed=True) for i in range(0, len(raw), 2)
        )
        return AudioBuffer(samples=samples, sample_rate=w.getframerate())


def write_wav(path: str, buf: AudioBuffer) -> None:
    """Write ``buf`` to ``path`` as a mono PCM16 WAV."""
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(buf.sample_rate)
        data = b"".join(int(s).to_bytes(2, "little", signed=True) for s in buf.samples)
        w.writeframes(data)
