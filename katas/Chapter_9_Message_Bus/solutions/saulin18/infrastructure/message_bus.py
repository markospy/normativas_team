from typing import Any, Callable, Dict, List, Type
from collections import deque

from ..domain.domain_events import Event


class MessageBus:
    def __init__(self, handlers: Dict[Type[Event], List[Callable[[Event, Any], None]]] | None = None) -> None:
        self.handlers: Dict[Type[Event], List[Callable[[Event, Any], None]]] = handlers or {}
        self._processing: bool = False
        self._event_queue: deque = deque()

    def register(self, event_type: Type[Event], handler: Callable[[Event, Any], None]) -> None:
        self.handlers.setdefault(event_type, []).append(handler)

    def handle(self, event: Event, uow: Any) -> None:
       
        self._event_queue.append((event, uow))
        
        if not self._processing:
            self._processing = True
            try:
                while self._event_queue:
                    current_event, current_uow = self._event_queue.popleft()
                    self._execute_handlers(current_event, current_uow)
                    self._collect_new_events(current_uow)
            finally:
                self._processing = False

    def _execute_handlers(self, event: Event, uow: Any) -> None:
     
        event_type = type(event)
        if event_type in self.handlers:
            for handler in self.handlers[event_type]:
                handler(event, uow)

    def _collect_new_events(self, uow: Any) -> None:
     
        if hasattr(uow, 'seen'):
            for obj in uow.seen:
                if hasattr(obj, "events") and obj.events:
                    events_to_publish = list(obj.events)
                    obj.events.clear()
                    for new_event in events_to_publish:
                        self._event_queue.append((new_event, uow))

    def publish(self, event: Event) -> None:
        for handler in self.handlers.get(type(event), []):
            handler(event)
