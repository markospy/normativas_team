from normativas_team.katas.Chapter_11_Event_Driven.solutions.saulin18.domain.events import NewPatientEvent, AppointmentRegistered

from typing import Any

def handle_new_patient_external(event: NewPatientEvent, uow: Any) -> None:
    print(f"New patient external event received: {event}")

def handle_appointment_registered(event: AppointmentRegistered, uow: Any) -> None:
    print(f"Patient registered event received: {event}")

