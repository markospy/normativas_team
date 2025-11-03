from abc import ABC, abstractmethod
from domain.abstract_repository import AbstractRepository
class AbstractUnitOfWork(ABC):
    pets: AbstractRepository
    appointments: AbstractRepository

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.rollback()

    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def rollback(self):
        pass