import dataclasses
from datetime import datetime
from dataclasses import dataclass



class Event:
    id: int
    name: str
    message: str
    def __init__(self, id: int, name: str, message: str):
        self.id = id
        self.name = name
        self.message = message

@dataclasses.dataclass
class AppointmentCreatedPayload():
    veterinary: str
    date: datetime
    pet: str
    

@dataclass(frozen=True)
class AppointmentCreatedEvent(Event):
    appointment_id: str
    message: AppointmentCreatedPayload
  

