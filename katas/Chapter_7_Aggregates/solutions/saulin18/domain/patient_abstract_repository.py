from abc import ABC, abstractmethod
from domain.models import Patient

class PatientAbstractRepository(ABC):
    @abstractmethod
    def get(self, id: int) -> Patient:
        raise NotImplementedError
    
    @abstractmethod
    def list(self) -> list[Patient]:
        raise NotImplementedError
    
    @abstractmethod
    def add(self, patient: Patient) -> None:
        raise NotImplementedError