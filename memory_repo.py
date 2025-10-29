from abstract_repo import PatientRepository
from entities import AnimalPatient

class MemoryPatientRepository(PatientRepository):
    def __init__(self):
        self._storage = {}

    def insert(self, patient: AnimalPatient):
        self._storage[patient.identifier] = patient

    def fetch(self, identifier: str):
        return self._storage.get(identifier)

    def all(self):
        return list(self._storage.values())