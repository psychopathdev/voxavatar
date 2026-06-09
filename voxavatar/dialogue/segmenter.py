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
    prev = ""
    chars = list(text)
    for i, ch in enumerate(chars):
        buf.append(ch)
        terminators = _RELAXED if (out or not first_strict) else _STRICT
        if ch in terminators:
            nxt = chars[i + 1] if i + 1 < len(chars) else ""
            # Ellipsis "..." — only break on the third dot.
            if ch == "." and (prev == "." or nxt == "."):
                prev = ch
                continue
            # "3.14" — don't split between digits.
            if ch == "." and prev.isdigit() and nxt.isdigit():
                prev = ch
                continue
            joined = "".join(buf).strip()
            if joined:
                out.append(joined)
            buf = []
        prev = ch
    rem = "".join(buf).strip()
    if rem:
        out.append(rem)
    return out


class StreamSegmenter:
    """Incremental segmenter for streaming LLM tokens.

    ``feed`` accepts a token (or any text chunk) and yields any complete
    segments that became available. ``flush`` releases the trailing buffer.
    """

    def __init__(self, first_strict: bool = True) -> None:
        self._first_strict = first_strict
        self._buf: list[str] = []
        self._first_seen = False

    def feed(self, chunk: str) -> list[str]:
        self._buf.append(chunk)
        full = "".join(self._buf)
        segments = split_sentences(full, first_strict=self._first_strict and not self._first_seen)
        if not segments:
            return []
        # If the buffer doesn't end on a terminator, the last segment is
        # still in flight — keep it for the next feed().
        last_complete = len(segments)
        if full and full[-1] not in _RELAXED:
            last_complete -= 1
        if last_complete <= 0:
            return []
        emitted = segments[:last_complete]
        # Compute how many chars to drop from the buffer. Whitespace between
        # segments is consumed too.
        consumed = 0
        s_iter = iter(emitted)
        target = next(s_iter, None)
        for i, c in enumerate(full):
            if target is None:
                consumed = i
                break
            if not target:
                target = next(s_iter, None)
                continue
            if c == target[0]:
                target = target[1:]
            consumed = i + 1
        self._buf = [full[consumed:]]
        self._first_seen = True
        return emitted

    def flush(self) -> list[str]:
        full = "".join(self._buf).strip()
        self._buf = []
        return [full] if full else []
