from core.config import DEFAULT_CONTEXT
from core.event_bus import EventBus
from core.plugin_manager import PluginManager
from core.schemas import Detection, Track


def build_demo_input():
    frame = None
    detections = [
        Detection(
            class_name="car",
            confidence=0.96,
            bbox=[100, 100, 220, 220],
            track_id=1,
        )
    ]
    tracks = [
        Track(
            track_id=1,
            class_name="car",
            bbox=[100, 100, 220, 220],
            center_history=[(160, 160), (162, 161), (163, 162), (164, 162)],
            last_speed=1.2,
            stationary_seconds=12.0,
        )
    ]
    return frame, detections, tracks


def main():
    plugin_manager = PluginManager()
    event_bus = EventBus()

    plugin_manager.load_camera_plugin("rtsp_camera")
    plugin_manager.load_violation_plugins(
        ["illegal_parking", "wrong_way", "lane_crossing"]
    )

    frame, detections, tracks = build_demo_input()
    context = DEFAULT_CONTEXT.copy()
    context["event_bus"] = event_bus

    for plugin in plugin_manager.violation_plugins:
        events = plugin.process(frame, detections, tracks, context)
        for event in events:
            event_bus.publish(event)

    print("Loaded camera plugins:", list(plugin_manager.camera_registry.keys()))
    print("Loaded violation plugins:", [plugin.name for plugin in plugin_manager.violation_plugins])
    print("Published events:", event_bus.get_events())


if __name__ == "__main__":
    main()
