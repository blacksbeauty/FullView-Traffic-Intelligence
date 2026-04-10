from __future__ import annotations

from .base import ViolationPlugin
from core.schemas import ViolationEvent


class LaneCrossingPlugin(ViolationPlugin):
    name = "lane_crossing"

    def process(self, frame, detections, tracks, context):
        lane_lines = context.get("lane_lines", [])
        events = []

        for track in tracks:
            if len(track.center_history) < 2:
                continue

            previous = track.center_history[-2]
            current = track.center_history[-1]
            for index, line in enumerate(lane_lines):
                if _segments_intersect(previous, current, line[0], line[1]):
                    events.append(
                        ViolationEvent(
                            plugin_name=self.name,
                            violation_type="lane_crossing",
                            track_id=track.track_id,
                            confidence=0.88,
                            detail=f"Track crossed lane line #{index + 1}.",
                            bbox=track.bbox,
                        )
                    )
                    break
        return events


def _orientation(a, b, c):
    value = (b[1] - a[1]) * (c[0] - b[0]) - (b[0] - a[0]) * (c[1] - b[1])
    if value == 0:
        return 0
    return 1 if value > 0 else 2


def _segments_intersect(p1, q1, p2, q2):
    o1 = _orientation(p1, q1, p2)
    o2 = _orientation(p1, q1, q2)
    o3 = _orientation(p2, q2, p1)
    o4 = _orientation(p2, q2, q1)
    return o1 != o2 and o3 != o4
