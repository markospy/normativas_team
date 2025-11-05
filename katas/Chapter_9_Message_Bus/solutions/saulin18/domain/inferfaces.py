from abc import ABC, abstractmethod
from typing import Any

from .domain_events import Event


class IMessageBus(ABC):
    @abstractmethod
    def handle(self, event: Event, uow: Any) -> None:   
        pass

    @abstractmethod
    def register(self, event_type: type, handler: Any) -> None:
        pass


class AbstractUnitOfWork(ABC):
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.rollback()
        return False

    @abstractmethod
    def commit(self) -> None:
        pass

    @abstractmethod
    def rollback(self) -> None:
        pass

    @abstractmethod
    def register(self, obj: Any) -> None:
        pass
