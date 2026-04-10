from abc import ABC, abstractmethod


class ViolationPlugin(ABC):
    name = "base"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    @abstractmethod
    def process(self, frame, detections, tracks, context):
        raise NotImplementedError
