"""Phoneme tools — ARPABET inventory and rule-based G2P."""

from __future__ import annotations

from voxavatar.phonemes.arpabet import (
    ALL_PHONEMES,
    CONSONANTS,
    SIL,
    VOWELS,
    is_stressed,
    strip_stress,
)
from voxavatar.phonemes.g2p import Phoneme, g2p, g2p_word

__all__ = [
    "ALL_PHONEMES",
    "CONSONANTS",
    "Phoneme",
    "SIL",
    "VOWELS",
    "g2p",
    "g2p_word",
    "is_stressed",
    "strip_stress",
]
