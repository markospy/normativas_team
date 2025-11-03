
from pydantic import BaseModel, Field
from dataclasses import dataclass, field
from uuid import UUID
from uuid import uuid4

class Event:
    pass

@dataclass(frozen=True)
class AppointmentRegistered(Event):
    patient_id: UUID
    name: str
    species: str
    event_id: UUID = field(default_factory=uuid4)

class NewPatientEvent(BaseModel, Event):  # ✅ Hereda de Event también
    patient_id: UUID
    name: str
    species: str
    breed: str
    age: int
    event_id: UUID = Field(default_factory=uuid4)
