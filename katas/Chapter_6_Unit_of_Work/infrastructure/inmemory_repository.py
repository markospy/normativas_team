from domain.abstract_repository import AbstractRepository

class InMemoryRepository(AbstractRepository):
    def __init__(self):
        self._data = {}

    def add(self, entity):
        self._data[entity.id] = entity

    def get(self, id):
        return self._data.get(id)
    
   