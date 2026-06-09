"""Viseme timeline — a sequence of mouth shapes with start/end times."""

from __future__ import annotations

from dataclasses import dataclass, field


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

    def sample(self, t: float) -> dict[str, float]:
        """Return per-viseme weights at time ``t``.

        Returns a flat dict ``{viseme_name: weight}`` summing to ≤1. Visemes
        not active at ``t`` are absent (zero by convention).
        """
        if not self.visemes:
            return {}
        # Locate the active viseme. A linear scan is fine — timelines are
        # short (a few seconds of speech ≈ tens of visemes).
        for v in self.visemes:
            if v.start_s <= t < v.end_s:
                return {v.name: v.intensity}
        return {}
