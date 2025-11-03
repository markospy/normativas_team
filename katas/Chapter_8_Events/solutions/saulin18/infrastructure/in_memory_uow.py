# katas/Chapter_8_Events/solutions/saulin18/infrastructure/in_memory_uow.py
from typing import Any, List

from ..domain.domain_events import Event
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

    def _publish_events(self) -> None:
        remaining = []
        for obj in self.seen:
            if getattr(obj, "events", None):
                for event in list(obj.events):
                    self.bus.publish(event)
                obj.events.clear()
            remaining.append(obj)
        self.seen = remaining