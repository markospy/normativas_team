from abc import ABC, abstractmethod
from uuid import UUID

from domain.models import BaseModel
from domain.models import Appointment
from domain.models import Vet


class AbstractRepository(ABC):
    @abstractmethod
    def get_appointment(self, id: UUID) -> BaseModel:
        pass
    
    @abstractmethod
    def get_vet(self, id: UUID) -> BaseModel:
        pass



class FakeRepository(AbstractRepository):
    def __init__(self, appointments: list[Appointment], vets: list[Vet]):
        self.appointments = {a.id: a for a in appointments}
        self.vets = {v.id: v for v in vets}

    def get_appointment(self, id: UUID) -> BaseModel:
        return self.appointments[id]
    
    def get_vet(self, id: UUID) -> BaseModel:
        return self.vets[id]
