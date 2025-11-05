from typing import Any, List

from .message_bus import MessageBus


class InMemoryUnitOfWork:
    def __init__(self, bus: MessageBus) -> None:
        self.seen: List[Any] = []
        self.bus = bus
        self.committed = False

    def register(self, obj: Any) -> None:
        self.seen.append(obj)

    def commit(self) -> None:
        self.committed = True
        self._publish_events()

    def rollback(self) -> None:
        self.committed = False
        self.seen = []

    def _publish_events(self) -> None:
        remaining = []
        for obj in self.seen:
            if getattr(obj, "events", None) and obj.events:
                events_to_publish = list(obj.events)
                obj.events.clear()
                for event in events_to_publish:
                    self.bus.handle(event, self)
            remaining.append(obj)
        self.seen = remaining

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.rollback()
        return False
