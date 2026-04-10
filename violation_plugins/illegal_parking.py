from __future__ import annotations

from .base import ViolationPlugin
from core.schemas import ViolationEvent


class IllegalParkingPlugin(ViolationPlugin):
    name = "illegal_parking"

    def process(self, frame, detections, tracks, context):
        min_stationary_seconds = self.config.get("min_stationary_seconds", 10.0)
        roi = context.get("no_parking_zone")
        events = []

        for track in tracks:
            if track.class_name not in {"car", "truck", "bus"}:
                continue
            if track.stationary_seconds < min_stationary_seconds:
                continue
            if roi and not _point_in_polygon(track.current_center, roi):
                continue

            events.append(
                ViolationEvent(
                    plugin_name=self.name,
                    violation_type="illegal_parking",
                    track_id=track.track_id,
                    confidence=round(min(0.99, 0.60 + track.stationary_seconds / 30), 2),
                    detail=f"Vehicle stayed for {track.stationary_seconds:.1f}s.",
                    bbox=track.bbox,
                )
            )
        return events


def _point_in_polygon(point, polygon):
    x, y = point
    inside = False
    j = len(polygon) - 1
    for i in range(len(polygon)):
        xi, yi = polygon[i]
        xj, yj = polygon[j]
        intersects = ((yi > y) != (yj > y)) and (
            x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-6) + xi
        )
        if intersects:
            inside = not inside
        j = i
    return inside
