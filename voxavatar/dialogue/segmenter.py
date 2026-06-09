"""Sentence segmenter for streaming LLM output.

The classic two-tier rule from production talking-head systems: the first
segment is held back until a *strict* terminator (``. ! ? ; \\n``) arrives so
the TTS doesn't trip over a half-sentence; later segments emit on any of a
*relaxed* set that also includes commas, dashes, and CJK terminators —
shorter chunks keep perceived latency low once the first one is out.
"""

from __future__ import annotations

_STRICT = ".!?;\n"
_RELAXED = _STRICT + ",-—、。！？"


def split_sentences(text: str, first_strict: bool = True) -> list[str]:
    """Two-tier sentence split.

    When ``first_strict`` is true (the default), the very first segment must
    end on a *strict* terminator; subsequent segments break on any *relaxed*
    terminator. This matches the production behavior described in the
    digital-human literature: low first-token latency, then short chunks.
    """
    out: list[str] = []
    buf: list[str] = []
    for ch in text:
        buf.append(ch)
        terminators = _RELAXED if (out or not first_strict) else _STRICT
        if ch in terminators:
            joined = "".join(buf).strip()
            if joined:
                out.append(joined)
            buf = []
    rem = "".join(buf).strip()
    if rem:
        out.append(rem)
    return out
