from uuid import UUID
from enum import Enum


class ConsultStatus(Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    ATTENDED = "attended"


class NoAvailableVet(Exception):
    pass


class BaseModel:
    def __init__(self, id: UUID):
        self.id = id


class Vet(BaseModel):
    def __init__(self, id: UUID, name: str, specialty: str, assigned_consults: list["Consult"] = []):
        super().__init__(id)
        self.name = name
        self.specialty = specialty
        self.assigned_consults = assigned_consults

    def can_consult(self, consult: "Consult"):
        return self.specialty == consult.species and len(self.assigned_consults) < 3

    def attend_consult(self, consult: "Consult"):
        consult.status = ConsultStatus.ASSIGNED
        self.assigned_consults.append(consult)


class Consult(BaseModel):
    def __init__(self, id: UUID, consult_id: str, species: str):
        super().__init__(id)
        self.consult_id = consult_id
        self.species = species
        self.status = ConsultStatus.PENDING


def assign_consult(vets: list[Vet], consult: Consult) -> Vet:
    for vet in vets:
        if vet.can_consult(consult):
            vet.attend_consult(consult)
            return vet
    raise NoAvailableVet("No vet available")
