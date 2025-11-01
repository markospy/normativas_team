from typing import Any
from ..domain.events import AppointmentRegistered, AppointmentCancelled

def handle_appointment_registered(event: AppointmentRegistered, uow: Any) -> None:
    print(f"Sending reminder for appointment {event.appointment_id} on {event.date}")

def handle_appointment_cancelled(event: AppointmentCancelled, uow: Any) -> None:
    print(f"Appointment {event.appointment_id} cancelled. Reason: {event.reason}")