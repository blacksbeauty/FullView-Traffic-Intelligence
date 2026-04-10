from abc import ABC, abstractmethod
from typing import Any


class CameraPlugin(ABC):
    name = "base_camera"

    def __init__(self, config: dict | None = None):
        self.config = config or {}
        self.connected = False

    @abstractmethod
    def connect(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def read(self) -> tuple[bool, Any]:
        raise NotImplementedError

    @abstractmethod
    def reconnect(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def close(self) -> None:
        raise NotImplementedError

    def health(self) -> dict:
        return {"name": self.name, "connected": self.connected}
