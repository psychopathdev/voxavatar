"""Stdlib-only WAV reader/writer for mono PCM16.

We intentionally support ONLY 16-bit signed PCM WAV files. Float-encoded WAV
(WAVE_FORMAT_IEEE_FLOAT) is rejected up front rather than silently mis-decoded
through :mod:`wave`'s integer interface — a corrupt-looking transcript is worse
than a clear error message.
"""

from __future__ import annotations

import wave

from voxavatar.exceptions import AudioFormatError
from voxavatar.types import AudioBuffer


def read_wav(path: str) -> AudioBuffer:
    """Read a mono PCM16 WAV file and return an :class:`AudioBuffer`.

    Raises :class:`AudioFormatError` for non-mono, non-PCM16, or float WAV files.
    """
    with wave.open(path, "rb") as w:
        if w.getnchannels() != 1:
            raise AudioFormatError(f"expected mono, got {w.getnchannels()} channels")
        if w.getsampwidth() != 2:
            raise AudioFormatError(
                f"expected 16-bit PCM, got sampwidth={w.getsampwidth()} bytes"
            )
        comp = w.getcomptype()
        if comp != "NONE":
            raise AudioFormatError(f"expected uncompressed PCM, got comptype={comp!r}")
        n = w.getnframes()
        raw = w.readframes(n)
        samples = tuple(
            int.from_bytes(raw[i : i + 2], "little", signed=True) for i in range(0, len(raw), 2)
        )
        return AudioBuffer(samples=samples, sample_rate=w.getframerate())


def write_wav(path: str, buf: AudioBuffer) -> None:
    """Write ``buf`` to ``path`` as a mono PCM16 WAV.

    Samples outside the signed-16-bit range are clamped rather than raising —
    synthesizers occasionally overshoot and a hard crash here is unhelpful.
    """
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(buf.sample_rate)
        data = b"".join(
            max(-32768, min(32767, int(s))).to_bytes(2, "little", signed=True)
            for s in buf.samples
        )
        w.writeframes(data)


# TODO: browsers send audio as WebM/Opus over MediaRecorder, not WAV. Decoding
# that needs a real codec (pyav / ffmpeg) which we deliberately keep out of the
# zero-dependency core. A `voxavatar-webm` extra is the likely home for it.

