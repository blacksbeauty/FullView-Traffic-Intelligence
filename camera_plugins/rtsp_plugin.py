from __future__ import annotations

from typing import Any

from .base import CameraPlugin

try:
    import cv2
except ImportError:  # pragma: no cover - keeps skeleton usable without OpenCV
    cv2 = None


class RtspCameraPlugin(CameraPlugin):
    name = "rtsp_camera"

    def __init__(self, config: dict | None = None):
        super().__init__(config)
        self.stream_url = self.config.get("stream_url", "")
        self.capture = None
        self.last_error = ""

    def connect(self) -> bool:
        if cv2 is None:
            self.last_error = "OpenCV is not installed."
            self.connected = False
            return False

        self.capture = cv2.VideoCapture(self.stream_url)
        self.connected = bool(self.capture and self.capture.isOpened())
        if not self.connected:
            self.last_error = f"Failed to connect: {self.stream_url}"
        return self.connected

    def read(self) -> tuple[bool, Any]:
        if not self.connected or self.capture is None:
            return False, None

        success, frame = self.capture.read()
        if not success:
            self.connected = False
            self.last_error = "Failed to read frame from RTSP stream."
        return success, frame

    def reconnect(self) -> bool:
        self.close()
        return self.connect()

    def close(self) -> None:
        if self.capture is not None:
            self.capture.release()
        self.capture = None
        self.connected = False

    def health(self) -> dict:
        status = super().health()
        status.update(
            {
                "stream_url": self.stream_url,
                "last_error": self.last_error,
            }
        )
        return status
