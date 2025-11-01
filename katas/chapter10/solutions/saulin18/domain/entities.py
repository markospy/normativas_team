from datetime import datetime
from typing import List
from uuid import uuid4, UUID
from .events import Event, AppointmentRegistered, AppointmentCancelled
from enum import Enum

class AppointmentStatus(Enum):
    PENDING = "pending"
    REGISTERED = "registered"
    CANCELLED = "cancelled"

class Appointment:
    id: UUID
    patient_id: str
    date: datetime
    reason: str
    events: List[Event]
    status: AppointmentStatus

    def __init__(self, patient_id: str, date: datetime, reason: str):
        self.id = uuid4()
        self.patient_id = patient_id
        self.date = date
        self.reason = reason
        self.events = []
        self.status = AppointmentStatus.PENDING
        
        
    def register(self):
        if self.status != AppointmentStatus.PENDING:
            raise AppointmentNotPendingError("Appointment is not pending")
        self.status = AppointmentStatus.REGISTERED
        self.events.append(AppointmentRegistered(appointment_id=self.id, date=self.date, reason=self.reason))
        
    def cancel(self, reason: str):
        if self.status != AppointmentStatus.REGISTERED:
            raise AppointmentNotRegisteredError("Appointment is not registered")
        self.status = AppointmentStatus.CANCELLED
        self.events.append(AppointmentCancelled(appointment_id=self.id, reason=reason))
        
class AppointmentNotRegisteredError(Exception):
    pass
class AppointmentNotPendingError(Exception):
    pass
        