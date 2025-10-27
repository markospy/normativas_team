from abc import ABC, abstractmethod
from uuid import UUID

from domain.models import BaseModel


class AbstractRepository(ABC):
    @abstractmethod
    def add(self, entity: BaseModel):
        raise NotImplementedError()

    @abstractmethod
    def get(self, id: UUID) -> BaseModel:
        raise NotImplementedError()

    @abstractmethod
    def list(self) -> list[BaseModel]:
        raise NotImplementedError()
