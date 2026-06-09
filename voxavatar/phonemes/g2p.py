"""Grapheme-to-phoneme conversion.

A tiny rule-based G2P. Production callers should plug in a real engine
(e.g. CMUdict + g2p-en) by registering an LLM-style adapter, but for offline
use and tests this is enough to drive the viseme generator with sensible
mouth shapes.
"""

from __future__ import annotations

from dataclasses import dataclass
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


@dataclass(frozen=True)
class Phoneme:
    """A phoneme with an estimated duration in seconds."""

    symbol: str
    duration_s: float = 0.08


def g2p(text: str, default_duration: float = 0.08) -> list[Phoneme]:
    """Phonemize a full piece of text.

    Whitespace becomes a SIL phoneme; punctuation is ignored. Vowels get a
    slightly longer default duration than consonants — a tiny hand-tuned bias
    that makes the resulting viseme timeline feel more natural.
    """
    out: list[Phoneme] = []
    for raw in _expand_contractions(text).split():
        word = "".join(c for c in raw if c.isalpha())
        if not word:
            continue
        for sym in g2p_word(word):
            dur = default_duration * (1.4 if sym in _VOWEL_SET else 1.0)
            out.append(Phoneme(symbol=sym, duration_s=dur))
        out.append(Phoneme(symbol="SIL", duration_s=default_duration * 0.5))
    return out


#: Common English contractions, expanded so the G2P sees real words.
_CONTRACTIONS: dict[str, str] = {
    "don't": "do not",
    "won't": "will not",
    "can't": "can not",
    "i'm": "i am",
    "it's": "it is",
    "you're": "you are",
    "we're": "we are",
    "they're": "they are",
    "i've": "i have",
    "i'll": "i will",
    "let's": "let us",
}


def _expand_contractions(text: str) -> str:
    words = text.split()
    return " ".join(_CONTRACTIONS.get(w.lower(), w) for w in words)


_VOWEL_SET = frozenset(
    {"AA", "AE", "AH", "AO", "AW", "AY", "EH", "ER", "EY", "IH", "IY", "OW", "OY", "UH", "UW"}
)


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
