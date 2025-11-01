from abc import ABC, abstractmethod
from typing import Any
from .events import Event

class IUnitOfWork(ABC):
    @abstractmethod
    def commit(self) -> None:
        pass
    
    @abstractmethod
    def rollback(self) -> None:
        pass
    
    @abstractmethod
    def register(self, obj: Any) -> None:
        pass
    
class IMessageBus(ABC):
    @abstractmethod
    def handle(self, message: Any, uow: Any) -> None:
        pass
    
    @abstractmethod
    def register_event_handler(self, event_type: type, handler: Any) -> None:
        pass
    
    @abstractmethod
    def register_command_handler(self, command_type: type, handler: Any) -> None:
        pass