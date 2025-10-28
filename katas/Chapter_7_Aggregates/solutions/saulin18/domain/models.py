

from datetime import datetime
from enum import Enum
from typing import Optional


class AppointmentStatus(Enum):
    PENDING = "pending"
    CANCELLED = "cancelled"
    SCHEDULED = "scheduled"

class Appointment():
    reason: str
    date: datetime
    status: AppointmentStatus
    
    def __init__(self, reason: str, date: datetime, status: AppointmentStatus) -> None:
        self.reason = reason
        self.date = date
        self.status = status
           
    def cancel(self) -> None:
        if self.status != AppointmentStatus.SCHEDULED:
            raise ValueError("Appointment is not scheduled")
        self.status = AppointmentStatus.CANCELLED
    
class Patient:
    def __init__(self, id: int, name: str, appointments: Optional[list[Appointment]] = []) -> None:
        self.id = id
        self.name = name
        self._appointments = appointments or []
    
    def schedule_appointment(self, date: datetime, reason: str) -> None:
        if len([appointment for appointment in self.get_appointments() if appointment.date.date() == date.date()]) >= 2:
            raise ValueError("Patient has too many appointments")
        self.get_appointments().append(Appointment(reason, date, AppointmentStatus.PENDING))
    
    def cancel_appointment(self, date: datetime) -> None:
        for appointment in self.get_appointments():
            if appointment.date.date() == date.date():
                appointment.cancel()
                self._appointments.remove(appointment)
                return
        raise ValueError("Appointment not found")
    
    def get_appointments(self) -> list[Appointment]:
        return self._appointments