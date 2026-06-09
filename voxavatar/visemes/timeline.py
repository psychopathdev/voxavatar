"""Viseme timeline — a sequence of mouth shapes with start/end times."""

from __future__ import annotations

import json
from collections.abc import Iterable
from dataclasses import asdict, dataclass, field

from voxavatar.phonemes.g2p import Phoneme
from voxavatar.visemes.mapping import phoneme_to_viseme, vowel_openness


@dataclass(frozen=True)
class Viseme:
    """A single mouth shape held over an interval."""

    name: str
    start_s: float
    end_s: float
    intensity: float = 1.0

    @property
    def duration_s(self) -> float:
        return self.end_s - self.start_s


@dataclass
class VisemeTimeline:
    """An ordered list of :class:`Viseme` records."""

    visemes: list[Viseme] = field(default_factory=list)

    @property
    def duration_s(self) -> float:
        return self.visemes[-1].end_s if self.visemes else 0.0

    def sample(
        self, t: float, attack_ms: float = 30.0, release_ms: float = 60.0
    ) -> dict[str, float]:
        """Return per-viseme weights at time ``t``.

        Returns a flat dict ``{viseme_name: weight}`` summing to ≤1. Visemes
        not active at ``t`` are absent (zero by convention).

        ``attack_ms`` / ``release_ms`` define a linear envelope so each
        viseme ramps in and out rather than popping on and off.
        """
        if not self.visemes:
            return {}
        attack_s = attack_ms / 1000.0
        release_s = release_ms / 1000.0
        for v in self.visemes:
            if v.start_s <= t < v.end_s:
                # Attack at the start of the viseme.
                weight = v.intensity
                if t - v.start_s < attack_s:
                    weight *= (t - v.start_s) / attack_s
                # Release at the end.
                tail = v.end_s - t
                if tail < release_s:
                    weight *= tail / release_s
                return {v.name: max(0.0, min(1.0, weight))}
        return {}

    def to_json(self, indent: int | None = 2) -> str:
        """Serialize the timeline as JSON.

        The output shape is intentionally flat — runtimes that consume the
        timeline only need ``name``, ``start_s``, ``end_s``, ``intensity``.
        """
        return json.dumps({"visemes": [asdict(v) for v in self.visemes]}, indent=indent)

    def coarticulate(self, blend: float = 0.25) -> VisemeTimeline:
        """Return a copy with neighbouring visemes overlapping by ``blend``.

        Real mouths anticipate the next shape and linger on the previous one;
        a hard cut between visemes looks robotic. We nudge each viseme to start
        a fraction of the *previous* viseme's tail early, which the
        attack/release envelope in :meth:`sample` then cross-fades.
        ``blend`` is clamped to [0, 0.5] to avoid reordering events.
        """
        blend = max(0.0, min(0.5, blend))
        if blend == 0.0 or len(self.visemes) < 2:
            return VisemeTimeline(visemes=list(self.visemes))
        out: list[Viseme] = []
        for i, v in enumerate(self.visemes):
            start = v.start_s
            if i > 0:
                prev = self.visemes[i - 1]
                start = max(prev.start_s, v.start_s - prev.duration_s * blend)
            out.append(Viseme(name=v.name, start_s=start, end_s=v.end_s, intensity=v.intensity))
        return VisemeTimeline(visemes=out)

    def merge(self, other: VisemeTimeline, gap_s: float = 0.0) -> VisemeTimeline:
        """Concatenate ``other`` after this timeline, offset by its duration.

        Useful for stitching per-sentence timelines into one stream — e.g. when
        the pipeline emits a :class:`VisemeEvent` per sentence and a consumer
        wants the whole utterance as a single track.
        """
        offset = self.duration_s + gap_s
        merged = list(self.visemes)
        for v in other.visemes:
            merged.append(
                Viseme(
                    name=v.name,
                    start_s=v.start_s + offset,
                    end_s=v.end_s + offset,
                    intensity=v.intensity,
                )
            )
        return VisemeTimeline(visemes=merged)


def build_from_phonemes(phonemes: Iterable[Phoneme]) -> VisemeTimeline:
    """Translate a phoneme sequence into a :class:`VisemeTimeline`.

    Each phoneme becomes one viseme whose duration matches the phoneme's
    duration. Vowels are intensity-scaled by :func:`vowel_openness` so that
    stressed open vowels open the mouth wider than schwa or hesitations.
    """
    timeline = VisemeTimeline()
    t = 0.0
    for ph in phonemes:
        viseme_name = phoneme_to_viseme(ph.symbol)
        intensity = vowel_openness(ph.symbol) if viseme_name in {"aa", "E", "I", "O", "U"} else 1.0
        if intensity == 0.0 and viseme_name in {"aa", "E", "I", "O", "U"}:
            intensity = 0.8  # non-stress fallback for vowels
        timeline.visemes.append(
            Viseme(name=viseme_name, start_s=t, end_s=t + ph.duration_s, intensity=intensity)
        )
        t += ph.duration_s
    return timeline
