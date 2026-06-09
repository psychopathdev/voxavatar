"""Grapheme-to-phoneme conversion.

A tiny rule-based G2P. Production callers should plug in a real engine
(e.g. CMUdict + g2p-en) by registering an LLM-style adapter, but for offline
use and tests this is enough to drive the viseme generator with sensible
mouth shapes.
"""

from __future__ import annotations

from functools import lru_cache

# Multi-character digraphs are matched first so that "sh", "ch", "th", "ng"
# produce a single phoneme instead of two unrelated ones.
_DIGRAPHS: dict[str, str] = {
    "sh": "SH",
    "ch": "CH",
    "th": "TH",
    "ph": "F",
    "ng": "NG",
    "ck": "K",
    "qu": "K",
    "wh": "W",
}

# Direct character → phoneme guesses for the easy cases.
_LETTER_TO_PHONEME: dict[str, str] = {
    "a": "AA",
    "b": "B",
    "c": "K",
    "d": "D",
    "e": "EH",
    "f": "F",
    "g": "G",
    "h": "HH",
    "i": "IH",
    "j": "JH",
    "k": "K",
    "l": "L",
    "m": "M",
    "n": "N",
    "o": "OW",
    "p": "P",
    "q": "K",
    "r": "R",
    "s": "S",
    "t": "T",
    "u": "AH",
    "v": "V",
    "w": "W",
    "x": "K",
    "y": "Y",
    "z": "Z",
}


def g2p_word(word: str) -> list[str]:
    """Return the phonemes for a single word."""
    return list(_g2p_cached(word))


@lru_cache(maxsize=4096)
def _g2p_cached(word: str) -> tuple[str, ...]:
    out: list[str] = []
    s = word.lower()
    # Silent-e heuristic: a trailing 'e' after a consonant lengthens the vowel
    # and is itself silent (e.g. "bake", "cute"). Skip it before scanning.
    if (
        len(s) > 2
        and s.endswith("e")
        and s[-2] not in "aeiouy"
        and any(c in "aeiouy" for c in s[:-1])
    ):
        s = s[:-1]
    # Collapse double consonants ("better" -> "beter") so we don't emit two B's.
    if len(s) >= 2:
        collapsed = [s[0]]
        for ch in s[1:]:
            if ch == collapsed[-1] and ch not in "aeiouy":
                continue
            collapsed.append(ch)
        s = "".join(collapsed)
    i = 0
    while i < len(s):
        # Try a digraph at this position first.
        if i + 1 < len(s):
            dg = s[i : i + 2]
            ph = _DIGRAPHS.get(dg)
            if ph is not None:
                out.append(ph)
                i += 2
                continue
        ph = _LETTER_TO_PHONEME.get(s[i])
        if ph is not None:
            out.append(ph)
        i += 1
    return tuple(out)
