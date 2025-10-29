from infrastructure.inmemory_repository import InMemoryRepository
from domain.uow import AbstractUnitOfWork
class InMemoryUnitOfWork(AbstractUnitOfWork):
    def __init__(self):
    
        self.pets = InMemoryRepository()
        self.appointments = InMemoryRepository()
        self.committed = False

    def commit(self):
        self.committed = True

    def rollback(self):
        self.committed = False
     
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Si hubo una excepción, hace rollback; si no, hace commit
        if exc_type:
            self.rollback()
        else:
            self.commit()    