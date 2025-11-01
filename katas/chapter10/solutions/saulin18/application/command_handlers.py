from typing import Any
from datetime import datetime
from ..domain.commands import RegisterAppointment, CancelAppointment
from ..domain.entities import Appointment

def handle_register_appointment(command: RegisterAppointment, uow: Any) -> None:
    appointment = Appointment(
        command.patient_id,
        datetime.fromisoformat(command.date),
        command.reason
    )
    appointment.register()
    uow.register(appointment)

def handle_cancel_appointment(command: CancelAppointment, uow: Any) -> None:
    for obj in uow.seen:
        if hasattr(obj, 'id') and str(obj.id) == command.appointment_id:
            obj.cancel(command.reason)
            break