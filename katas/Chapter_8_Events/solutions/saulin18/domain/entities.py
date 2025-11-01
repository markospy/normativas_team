from datetime import datetime
from typing import List
from uuid import uuid4
from uuid import UUID

from .domain_events import Event, AppointmentCreatedEvent, AppointmentCreatedPayload

class Appointment:
    id: UUID
    pet: str
    veterinary: str
    motive: str
    date: datetime
    events: List[Event]

    def __init__(self, id: UUID | None, pet: str, veterinary: str, motive: str, date: datetime):
        self.id = id or uuid4()
        self.pet = pet
        self.veterinary = veterinary
        self.motive = motive
        self.date = date
        self.events: List[Event] = []
        self.events.append(
            AppointmentCreatedEvent(
                appointment_id=str(self.id),
                message=AppointmentCreatedPayload(
                    veterinary=self.veterinary,
                    date=self.date,
                    pet=self.pet,
                )
            )
        )


