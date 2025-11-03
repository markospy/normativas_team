from typing import Any, List, Set
from uuid import UUID
from ..domain.interfaces import IUnitOfWork, IMessageBus

class InMemoryUnitOfWork(IUnitOfWork):
    def __init__(self, bus: IMessageBus) -> None:
        self.seen: List[Any] = []
        self.bus = bus
        self.committed = False
        self.proccesed_event_ids: Set[UUID] = set()

    def register(self, obj: Any) -> None: 
        self.seen.append(obj)
        
    def is_event_processed(self, event_id: UUID) -> bool:
        return event_id in self.proccesed_event_ids

    def mark_event_as_processed(self, event_id: UUID) -> None:
        self.proccesed_event_ids.add(event_id)

    def commit(self) -> None:
        self.committed = True
        self._publish_events()

    def rollback(self) -> None:
        self.committed = False
        self.seen = []

    def _publish_events(self) -> None:
        remaining = []
        for obj in self.seen:
            if hasattr(obj, "events") and obj.events:
                events_to_publish = list(obj.events)
                obj.events.clear()    
                for event in events_to_publish:
                    if not self.is_event_processed(event.event_id):
                        self.bus.handle(event, self)
                        self.mark_event_as_processed(event.event_id)
            remaining.append(obj)
        self.seen = remaining

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.rollback()
        return False