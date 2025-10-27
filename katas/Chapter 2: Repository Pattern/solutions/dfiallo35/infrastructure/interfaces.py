from abc import ABC, abstractmethod
from uuid import UUID

from domain.models import Pet


class AbstractRepository(ABC):
    @abstractmethod
    def add(self, pet: Pet):
        raise NotImplementedError()

    @abstractmethod
    def get(self, pet_id: UUID) -> Pet:
        raise NotImplementedError()

    @abstractmethod
    def list(self) -> list[Pet]:
        raise NotImplementedError()
