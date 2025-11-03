
from abc import ABC, abstractmethod
from typing import Any
from uuid import UUID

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
    
    @abstractmethod
    def is_event_processed(self, event_id: UUID) -> bool:
        pass
    
    @abstractmethod
    def mark_event_as_processed(self, event_id: UUID) -> None:
        pass

class IMessageBus(ABC):
    @abstractmethod
    def handle(self, message: Any, uow: Any) -> None:
        pass
    
    @abstractmethod
    def register_event_handler(self, event_type: type, handler: Any) -> None:
        pass
    



