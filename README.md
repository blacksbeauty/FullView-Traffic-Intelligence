# edge-box prototype

This folder contains a minimal plugin-based edge-box prototype for the
"全视智眼" project.

## Structure

- `camera_plugins/`: camera access plugins
- `violation_plugins/`: rule-based violation detection plugins
- `core/`: shared schemas, event bus, plugin manager, and config
- `app.py`: small demo entry point

## Current plugins

- Camera plugin: `rtsp_camera`
- Violation plugins:
  - `illegal_parking`
  - `wrong_way`
  - `lane_crossing`

## Next steps

1. Replace mock `Detection` and `Track` data in `app.py` with YOLO + tracker output.
2. Add a real RTSP stream URL to `RtspCameraPlugin`.
3. Connect published `ViolationEvent` records to your frontend or backend API.
