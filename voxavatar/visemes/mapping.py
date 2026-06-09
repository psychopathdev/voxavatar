"""ARPABET phoneme → OVR15 viseme mapping.

Derived by hand from the Oculus Lipsync documentation and cross-checked with
the typical CMU Sphinx mappings. Where a phoneme has multiple credible
visemes (e.g. "L" sometimes maps to "nn" and sometimes to its own shape) we
pick the more visually distinctive one.
"""

from __future__ import annotations

from voxavatar.phonemes.arpabet import SIL, strip_stress

#: Phoneme → OVR15 viseme name.
ARPABET_TO_OVR15: dict[str, str] = {
    # Vowels — chosen by mouth openness and lip rounding.
    "AA": "aa",  # odd      — wide open
    "AE": "aa",  # at       — open, spread
    "AH": "aa",  # hut      — neutral open
    "AO": "O",   # ought    — rounded
    "AW": "aa",  # cow      — diphthong starts open
    "AY": "aa",  # hide     — diphthong starts open
    "EH": "E",   # ed       — mid-front
    "ER": "E",   # hurt
    "EY": "E",   # ate
    "IH": "I",   # it       — high-front
    "IY": "I",   # eat
    "OW": "O",   # oat
    "OY": "O",
    "UH": "U",   # hood     — rounded
    "UW": "U",   # two
    # Consonants
    "B":  "PP",
    "P":  "PP",
    "M":  "PP",
    "F":  "FF",
    "V":  "FF",
    "TH": "TH",
    "DH": "TH",
    "T":  "DD",
    "D":  "DD",
    "N":  "DD",
    "K":  "kk",
    "G":  "kk",
    "HH": "kk",
    "CH": "CH",
    "JH": "CH",
    "SH": "CH",
    "ZH": "CH",
    "S":  "SS",
    "Z":  "SS",
    "NG": "nn",
    "L":  "nn",
    "R":  "RR",
    "Y":  "I",
    "W":  "U",
    SIL:  "sil",
}


def phoneme_to_viseme(phoneme: str) -> str:
    """Return the OVR15 viseme for an ARPABET phoneme.

    Stress markers (``AA1``, ``IH2``…) are stripped automatically.
    Unknown phonemes map to ``"sil"``.
    """
    return ARPABET_TO_OVR15.get(strip_stress(phoneme), "sil")
