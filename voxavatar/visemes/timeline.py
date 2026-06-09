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
