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


class InMemoryRepository(AbstractRepository):
    def __init__(self):
        self.data = {}

    def add(self, entity):
        self.data[entity.id] = entity

    def get(self, id):
        return self.data.get(id)

    def list(self):
        return list(self.data.values())


class FakeRepository(AbstractRepository):
    def __init__(self, data_populated: list[BaseModel]):
        self.repo = InMemoryRepository()
        for entity in data_populated:
            self.repo.add(entity)

    def add(self, entity):
        self.repo.add(entity)

    def get(self, id):
        return self.repo.get(id)

    def list(self):
        return self.repo.list()
