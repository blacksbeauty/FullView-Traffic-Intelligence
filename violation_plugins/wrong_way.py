from __future__ import annotations

import math

from .base import ViolationPlugin
from core.schemas import ViolationEvent


class WrongWayPlugin(ViolationPlugin):
    name = "wrong_way"

    def process(self, frame, detections, tracks, context):
        allowed_direction = context.get("allowed_direction", (1.0, 0.0))
        min_distance = self.config.get("min_distance", 20.0)
        max_cosine = self.config.get("max_cosine", -0.3)
        events = []

        for track in tracks:
            if len(track.center_history) < 2:
                continue

            start = track.center_history[0]
            end = track.center_history[-1]
            vector = (end[0] - start[0], end[1] - start[1])
            distance = math.hypot(*vector)
            if distance < min_distance:
                continue

            cosine = _cosine_similarity(vector, allowed_direction)
            if cosine > max_cosine:
                continue

            events.append(
                ViolationEvent(
                    plugin_name=self.name,
                    violation_type="wrong_way",
                    track_id=track.track_id,
                    confidence=round(min(0.99, abs(cosine)), 2),
                    detail=f"Track moved against allowed direction. cosine={cosine:.2f}",
                    bbox=track.bbox,
                )
            )
        return events


def _cosine_similarity(v1, v2):
    dot = v1[0] * v2[0] + v1[1] * v2[1]
    norm1 = math.hypot(*v1)
    norm2 = math.hypot(*v2)
    if norm1 == 0 or norm2 == 0:
        return 1.0
    return dot / (norm1 * norm2)
