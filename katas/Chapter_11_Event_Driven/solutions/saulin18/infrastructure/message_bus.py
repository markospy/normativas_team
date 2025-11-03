from typing import Any, Callable, Dict, List, Type
from collections import deque

from ..domain.events import Event
from ..domain.interfaces import IMessageBus, IUnitOfWork


class MessageBus(IMessageBus):
    def __init__(
        self,
        event_handlers: Dict[Type[Event], List[Callable[[Event, Any], None]]]
        | None = None,
    ) -> None:
        self.event_handlers: Dict[Type[Event], List[Callable[[Event, Any], None]]] = (
            event_handlers or {}
        )
        self._processing: bool = False
        self._message_queue: deque = deque()

    def register_event_handler(
        self, event_type: Type[Event], handler: Callable[[Event, Any], None]
    ) -> None:
        self.event_handlers.setdefault(event_type, []).append(handler)

    def handle(self, message: Event, uow: IUnitOfWork) -> None:
        self._message_queue.append((message, uow))

        if not self._processing:
            self._processing = True
            try:
                while self._message_queue:
                    current_message, current_uow = self._message_queue.popleft()

                    if isinstance(current_message, Event):
                        # Verificar idempotencia si tiene event_id
                        if hasattr(current_message, 'event_id'):
                            event_id = current_message.event_id
                            if current_uow.is_event_processed(event_id):
                                continue  # Ya procesado, skip
                        
                        self._execute_event_handlers(current_message, current_uow)
                        
                        # Marcar como procesado si tiene event_id
                        if hasattr(current_message, 'event_id'):
                            current_uow.mark_event_as_processed(current_message.event_id)
                    self._collect_new_events(current_uow)
            finally:
                self._processing = False

    def _execute_event_handlers(self, event: Event, uow: Any) -> None:
        event_type = type(event)
        if event_type in self.event_handlers:
            for handler in self.event_handlers[event_type]:
                try:
                    handler(event, uow)
                except Exception as e:
                    print(f"Error en handler de evento {event_type.__name__}: {e}")
                    continue

    def _collect_new_events(self, uow: Any) -> None:
        if hasattr(uow, "seen"):
            for obj in uow.seen:
                if hasattr(obj, "events") and obj.events:
                    events_to_publish = list(obj.events)
                    obj.events.clear()
                    for new_event in events_to_publish:
                        self._message_queue.append((new_event, uow))
