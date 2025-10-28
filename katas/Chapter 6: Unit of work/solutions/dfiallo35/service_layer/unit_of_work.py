from abc import ABC, abstractmethod

from adapters.repository_memory import InMemoryRepository
from domain.abstract_repository import AbstractRepository


class AbstractUnitOfWork(ABC):
    pets: AbstractRepository
    consults: AbstractRepository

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


class InMemoryUnitOfWork(AbstractUnitOfWork):
    def __init__(self):
        self.pets = InMemoryRepository()
        self.consults = InMemoryRepository()
        self.committed = False

    def commit(self):
        self.committed = True

    def rollback(self):
        self.committed = False
    