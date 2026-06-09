"""ARPABET phoneme inventory.

We use the CMU 39-phoneme subset (no stress markers in the canonical names).
Splitting vowels / consonants makes downstream rules (vowel openness, viseme
mapping) simpler.
"""

from __future__ import annotations

VOWELS: tuple[str, ...] = (
    "AA",  # odd
    "AE",  # at
    "AH",  # hut
    "AO",  # ought
    "AW",  # cow
    "AY",  # hide
    "EH",  # ed
    "ER",  # hurt
    "EY",  # ate
    "IH",  # it
    "IY",  # eat
    "OW",  # oat
    "OY",  # toy
    "UH",  # hood
    "UW",  # two
)

CONSONANTS: tuple[str, ...] = (
    "B", "CH", "D", "DH", "F", "G", "HH", "JH", "K",
    "L", "M", "N", "NG", "P", "R", "S", "SH", "T",
    "TH", "V", "W", "Y", "Z", "ZH",
)

ALL_PHONEMES: tuple[str, ...] = VOWELS + CONSONANTS

#: Silence / pause marker — used at word boundaries.
SIL: str = "SIL"


def strip_stress(phoneme: str) -> str:
    """Strip the trailing 0/1/2 stress marker from a phoneme, if any.

    CMUdict-style entries carry a numeric stress suffix on vowels
    (e.g. ``"AA1"``). We keep the bare phoneme everywhere internally and
    only attach stress when synthesizing prosody.
    """
    if phoneme and phoneme[-1].isdigit():
        return phoneme[:-1]
    return phoneme


def is_stressed(phoneme: str) -> bool:
    """Return True if the phoneme carries primary (1) or secondary (2) stress."""
    return bool(phoneme) and phoneme[-1] in ("1", "2")
