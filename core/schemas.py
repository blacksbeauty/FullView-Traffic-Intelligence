from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Detection:
    class_name: str
    confidence: float
    bbox: list[float]
    track_id: int | None = None


@dataclass
class Track:
    track_id: int
    class_name: str
    bbox: list[float]
    center_history: list[tuple[float, float]] = field(default_factory=list)
    last_speed: float = 0.0
    stationary_seconds: float = 0.0

    @property
    def current_center(self) -> tuple[float, float]:
        if self.center_history:
            return self.center_history[-1]
        x1, y1, x2, y2 = self.bbox
        return ((x1 + x2) / 2, (y1 + y2) / 2)


@dataclass
class ViolationEvent:
    plugin_name: str
    violation_type: str
    track_id: int
    confidence: float
    detail: str
    bbox: list[float]
