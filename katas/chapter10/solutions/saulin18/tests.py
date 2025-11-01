from typing import Any

from normativas_team.katas.chapter10.solutions.saulin18.domain.entities import Appointment, AppointmentStatus
from normativas_team.katas.chapter10.solutions.saulin18.domain.events import AppointmentRegistered, AppointmentCancelled
from normativas_team.katas.chapter10.solutions.saulin18.domain.commands import RegisterAppointment, CancelAppointment
from normativas_team.katas.chapter10.solutions.saulin18.infraestructure.message_bus import MessageBus
from normativas_team.katas.chapter10.solutions.saulin18.infraestructure.in_memory_uow import InMemoryUnitOfWork
from normativas_team.katas.chapter10.solutions.saulin18.application.command_handlers import (
    handle_register_appointment,
    handle_cancel_appointment,
)
from normativas_team.katas.chapter10.solutions.saulin18.application.event_handlers import (
    handle_appointment_registered,
    handle_appointment_cancelled,
)


def test_register_appointment_generates_event():

    events_received = []
    
    def capture_handler(event: AppointmentRegistered, uow: Any) -> None:
        events_received.append(event)
        handle_appointment_registered(event, uow)
    
    bus = MessageBus()
    uow = InMemoryUnitOfWork(bus)
    
    bus.register_command_handler(RegisterAppointment, handle_register_appointment)
    bus.register_event_handler(AppointmentRegistered, capture_handler)
    
    command = RegisterAppointment(
        patient_id="DOG-123",
        date="2025-11-01T10:00:00",
        reason="Vaccination"
    )
    
    bus.handle(command, uow)
    
    assert len(uow.seen) == 1
    appointment = uow.seen[0]
    assert isinstance(appointment, Appointment)
    assert appointment.patient_id == "DOG-123"
    assert appointment.status == AppointmentStatus.REGISTERED
    assert len(events_received) == 1
    assert isinstance(events_received[0], AppointmentRegistered)
    assert events_received[0].appointment_id == appointment.id
    
    uow.commit()


def test_cancel_appointment_generates_event():

    events_received = []
    
    def capture_cancelled(event: AppointmentCancelled, uow: Any) -> None:
        events_received.append(event)
        handle_appointment_cancelled(event, uow)
    
    bus = MessageBus()
    bus.register_command_handler(RegisterAppointment, handle_register_appointment)
    bus.register_command_handler(CancelAppointment, handle_cancel_appointment)
    bus.register_event_handler(AppointmentCancelled, capture_cancelled)
    
    uow = InMemoryUnitOfWork(bus)
    
    command = RegisterAppointment(
        patient_id="DOG-123",
        date="2025-11-01T10:00:00",
        reason="Vaccination"
    )
    bus.handle(command, uow)
    
    appointment = uow.seen[0]
    appointment_id = str(appointment.id)
    
    cancel_command = CancelAppointment(
        appointment_id=appointment_id,
        reason="Patient is sick"
    )
    bus.handle(cancel_command, uow)
    
    assert appointment.status == AppointmentStatus.CANCELLED
    assert len(events_received) == 1
    assert isinstance(events_received[0], AppointmentCancelled)
    assert events_received[0].appointment_id == appointment.id
    assert events_received[0].reason == "Patient is sick"
    
    uow.commit()

def test_uow_commit_publishes_events():
    events_received = []
    
    def capture_handler(event: AppointmentRegistered, uow: Any) -> None:
        events_received.append(event)
        handle_appointment_registered(event, uow)
    
    appointment = Appointment(patient_id="DOG-123", date="2025-11-01T10:00:00", reason="Vaccination")
    appointment.register()
    bus = MessageBus()
    uow = InMemoryUnitOfWork(bus)
    uow.register(appointment)
    bus.register_event_handler(AppointmentRegistered, capture_handler)
    uow.commit()
    
    assert len(events_received) == 1
    assert isinstance(events_received[0], AppointmentRegistered)
    assert events_received[0].appointment_id == appointment.id
    assert events_received[0].date == appointment.date
    assert events_received[0].reason == appointment.reason
    
