from dataclasses import dataclass, field
from datetime import date
from typing import List

@dataclass
class Appointment:
    visit_date: date
    description: str
    vet: str

class AnimalPatient:
    def __init__(self, identifier: str, pet_name: str, kind: str, guardian: str):
        self.identifier = identifier
        self.pet_name = pet_name
        self.kind = kind
        self.guardian = guardian
        self.history: List[Appointment] = []

    def register_appointment(self, appointment: Appointment):
        self.history.append(appointment)