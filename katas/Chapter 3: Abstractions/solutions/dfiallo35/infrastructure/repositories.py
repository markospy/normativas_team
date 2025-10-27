from domain.models import BaseModel
from infrastructure.interfaces import AbstractRepository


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
