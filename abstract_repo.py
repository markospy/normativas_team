import abc
from typing import Optional, List
from entities import AnimalPatient

class PatientRepository(abc.ABC):
    @abc.abstractmethod
    def insert(self, patient: AnimalPatient):
        raise NotImplementedError

    @abc.abstractmethod
    def fetch(self, identifier: str) -> Optional[AnimalPatient]:
        raise NotImplementedError

    @abc.abstractmethod
    def all(self) -> List[AnimalPatient]:
        raise NotImplementedError