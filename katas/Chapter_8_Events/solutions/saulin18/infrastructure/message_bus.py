# katas/Chapter_8_Events/solutions/saulin18/infrastructure/message_bus.py
from typing import Callable, Dict, List, Type

from ..domain.domain_events import Event

class MessageBus:
    def __init__(self, handlers: Dict[Type[Event], List[Callable[[Event], None]]] | None = None) -> None:
        self.handlers: Dict[Type[Event], List[Callable[[Event], None]]] = handlers or {}

    def register(self, event_type: Type[Event], handler: Callable[[Event], None]) -> None:
        self.handlers.setdefault(event_type, []).append(handler)

    def publish(self, event: Event) -> None:
        for handler in self.handlers.get(type(event), []):
            handler(event)
