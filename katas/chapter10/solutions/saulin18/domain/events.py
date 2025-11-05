from dataclasses import dataclass
from uuid import UUID
from datetime import datetime
class Event:
    pass

@dataclass(frozen=True)
class AppointmentCancelled(Event):
    appointment_id: UUID
    reason: str
    
@dataclass(frozen=True)
class AppointmentRegistered(Event):
    appointment_id: UUID
    date: datetime
    reason: str