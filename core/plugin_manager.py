from camera_plugins import RtspCameraPlugin
from violation_plugins import IllegalParkingPlugin, LaneCrossingPlugin, WrongWayPlugin


class PluginManager:
    def __init__(self):
        self.camera_registry = {
            RtspCameraPlugin.name: RtspCameraPlugin,
        }
        self.violation_registry = {
            IllegalParkingPlugin.name: IllegalParkingPlugin,
            WrongWayPlugin.name: WrongWayPlugin,
            LaneCrossingPlugin.name: LaneCrossingPlugin,
        }
        self.camera_plugins = []
        self.violation_plugins = []

    def load_camera_plugin(self, name, config=None):
        plugin_cls = self.camera_registry[name]
        plugin = plugin_cls(config=config)
        self.camera_plugins.append(plugin)
        return plugin

    def load_violation_plugins(self, names, configs=None):
        configs = configs or {}
        plugins = []
        for name in names:
            plugin_cls = self.violation_registry[name]
            plugin = plugin_cls(config=configs.get(name, {}))
            self.violation_plugins.append(plugin)
            plugins.append(plugin)
        return plugins
