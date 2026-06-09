"""Tests for the ARPABET inventory."""

from __future__ import annotations

from voxavatar.phonemes import arpabet


def test_vowel_consonant_counts() -> None:
    # CMU 39-phoneme set: 15 vowels + 24 consonants.
    assert len(arpabet.VOWELS) == 15
    assert len(arpabet.CONSONANTS) == 24
    assert len(arpabet.ALL_PHONEMES) == 39


def test_no_overlap_between_vowels_and_consonants() -> None:
    assert not set(arpabet.VOWELS) & set(arpabet.CONSONANTS)


def test_strip_stress() -> None:
    assert arpabet.strip_stress("AA1") == "AA"
    assert arpabet.strip_stress("AA") == "AA"


def test_is_stressed() -> None:
    assert arpabet.is_stressed("AA1") is True
    assert arpabet.is_stressed("AA2") is True
    assert arpabet.is_stressed("AA0") is False
    assert arpabet.is_stressed("AA") is False
