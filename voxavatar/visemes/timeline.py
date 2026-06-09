"""Viseme timeline — a sequence of mouth shapes with start/end times."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field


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

    def sample(self, t: float, attack_ms: float = 30.0, release_ms: float = 60.0) -> dict[str, float]:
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
                return {v.name: weight}
        return {}

    def to_json(self, indent: int | None = 2) -> str:
        """Serialize the timeline as JSON.

        The output shape is intentionally flat — runtimes that consume the
        timeline only need ``name``, ``start_s``, ``end_s``, ``intensity``.
        """
        return json.dumps({"visemes": [asdict(v) for v in self.visemes]}, indent=indent)
