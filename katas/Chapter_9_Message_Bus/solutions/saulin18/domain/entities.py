from typing import List
from uuid import uuid4
from uuid import UUID
from enum import Enum
from .domain_events import Event, PetAdmitted, PetTreated, PetDischarged

class PetStatus(Enum):
    PENDING = 'pending'
    ADMITTED = 'admitted'
    TREATED = 'treated'
    DISCHARGED = 'discharged'


class Pet:
    id: UUID
    name: str
    species: str
    status: PetStatus  
    events: List[Event]
    treatments: List[str]

    def __init__(self, id: UUID | None, name: str, species: str):
        self.id = id or uuid4()
        self.name = name
        self.species = species
        self.status: PetStatus = PetStatus.PENDING
        self.events: List[Event] = []
        self.treatments: List[str] = []

    def admit(self) -> None:
        if self.status != PetStatus.PENDING:
            return
        self.status = PetStatus.ADMITTED
        self.events.append(
            PetAdmitted(
                pet_id=str(self.id),
                name=self.name,
                species=self.species
            )
        )

    def treat(self, treatment: str) -> None:
        if self.status != PetStatus.ADMITTED:
            return
        self.status = PetStatus.TREATED
        self.treatments.append(treatment)
        self.events.append(
            PetTreated(
                pet_id=str(self.id),
                treatment=treatment
            )
        )

    def discharge(self) -> None:
        if self.status != PetStatus.TREATED:
            return
        self.status = PetStatus.DISCHARGED
        self.events.append(
            PetDischarged(
                pet_id=str(self.id)
            )
        )
