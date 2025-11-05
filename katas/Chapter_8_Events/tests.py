
from datetime import datetime
from katas.Chapter_8_Events.solutions.saulin18.domain.entities import Appointment
from katas.Chapter_8_Events.solutions.saulin18.domain.domain_events import AppointmentCreatedEvent
from katas.Chapter_8_Events.solutions.saulin18.infrastructure.message_bus import MessageBus
from katas.Chapter_8_Events.solutions.saulin18.infrastructure.in_memory_uow import InMemoryUnitOfWork
from katas.Chapter_8_Events.solutions.saulin18.application.handlers import (
    notify_owner,
    add_loyalty_points,
)

def test_appointment_generates_event():
    appt = Appointment(None, pet="Luna", veterinary="Dr. Rojas", motive="Vacunación", date=datetime(2025, 10, 19))
    assert any(isinstance(e, AppointmentCreatedEvent) for e in appt.events)

def test_uow_commit_publishes_handlers(monkeypatch):
    received = []

    def handler(event: AppointmentCreatedEvent):
        received.append(("notified", event.message.pet))

    bus = MessageBus()
    bus.register(AppointmentCreatedEvent, handler)

    uow = InMemoryUnitOfWork(bus)
    appt = Appointment(None, pet="Luna", veterinary="Dr. Rojas", motive="Vacunación", date=datetime(2025, 10, 19))
    uow.register(appt)
    uow.commit()

    assert uow.committed is True
    assert ("notified", "Luna") in received
    assert len(appt.events) == 0

def test_handlers_are_called_and_printed(capsys):
    bus = MessageBus()
    bus.register(AppointmentCreatedEvent, notify_owner)
    bus.register(AppointmentCreatedEvent, add_loyalty_points)

    uow = InMemoryUnitOfWork(bus)
    appt = Appointment(None, pet="Luna", veterinary="Dr. Rojas", motive="Vacunación", date=datetime(2025, 10, 19))
    uow.register(appt)
    uow.commit()

    captured = capsys.readouterr()
    assert "Enviando recordatorio al dueño de Luna" in captured.out
    assert "Sumando puntos para Luna" in captured.out