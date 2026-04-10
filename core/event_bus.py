class EventBus:
    def __init__(self):
        self._events = []

    def publish(self, event):
        self._events.append(event)

    def get_events(self):
        return self._events[:]

    def clear(self):
        self._events.clear()
