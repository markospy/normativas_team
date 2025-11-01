from typing import Any, Callable, Dict, List, Type
from collections import deque

from ..domain.events import Event
from ..domain.commands import Command
from ..domain.interfaces import IMessageBus

class MessageBus(IMessageBus):
    def __init__(
        self,
        command_handlers: Dict[Type[Command], Callable[[Command, Any], None]] | None = None,
        event_handlers: Dict[Type[Event], List[Callable[[Event, Any], None]]] | None = None
    ) -> None:
        self.command_handlers: Dict[Type[Command], Callable[[Command, Any], None]] = command_handlers or {}
        self.event_handlers: Dict[Type[Event], List[Callable[[Event, Any], None]]] = event_handlers or {}
        self._processing: bool = False
        self._message_queue: deque = deque()

    def register_command_handler(self, command_type: Type[Command], handler: Callable[[Command, Any], None]) -> None:
        self.command_handlers[command_type] = handler

    def register_event_handler(self, event_type: Type[Event], handler: Callable[[Event, Any], None]) -> None:
        self.event_handlers.setdefault(event_type, []).append(handler)

    def handle(self, message: Command | Event, uow: Any) -> None:
        self._message_queue.append((message, uow))
        
        if not self._processing:
            self._processing = True
            try:
                while self._message_queue:
                    current_message, current_uow = self._message_queue.popleft()
                    if isinstance(current_message, Command):
                        self._execute_command_handler(current_message, current_uow)
                    elif isinstance(current_message, Event):
                        self._execute_event_handlers(current_message, current_uow)
                    self._collect_new_events(current_uow)
            finally:
                self._processing = False

    def _execute_command_handler(self, command: Command, uow: Any) -> None:
        command_type = type(command)
        if command_type in self.command_handlers:
            handler = self.command_handlers[command_type]
            handler(command, uow)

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
        if hasattr(uow, 'seen'):
            for obj in uow.seen:
                if hasattr(obj, "events") and obj.events:
                    events_to_publish = list(obj.events)
                    obj.events.clear()
                    for new_event in events_to_publish:
                        self._message_queue.append((new_event, uow))