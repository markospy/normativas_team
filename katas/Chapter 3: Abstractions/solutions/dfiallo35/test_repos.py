from uuid import uuid4
from datetime import datetime

from domain.models import Appointment, Pet, Vet
from infrastructure.repositories import FakeRepository
from application.services import schedule_appointment


def test_appointment_scheduled_correctly():
    id = uuid4()
    vet = Vet(id=id, name="Dra. López", specialty="Felinos", max_appointments=1)
    repo = FakeRepository([vet])
    pet = Pet(id=uuid4(), name="Michi", species="Gato", owner_name="Carlos")
    appointment = Appointment(id=uuid4(), date=datetime(2025, 10, 20), pet=pet)

    schedule_appointment(repo, appointment)

    assert appointment in vet.appointments
