from uuid import uuid4

from infrastructure.repositories import FakeRepository
from domain.models import Appointment, Vet, AppointmentStatus
from application.services import assign_appointment

class FakeSession:
    committed = False

    def commit(self):
        self.committed = True


def test_assign_appointment_success():
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.PENDING)
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    repo = FakeRepository([appointment], [vet])
    session = FakeSession()
    repo = FakeRepository([appointment], [vet])

    assign_appointment(appointment.id, vet.id, repo, session)

    assert appointment.status == AppointmentStatus.ASSIGNED
    assert appointment.vet.id == vet.id


def test_assign_appointment_fail_1():
    appointment = Appointment(
        uuid4(),
        "2025-10-19",
        AppointmentStatus.PENDING,
        Vet(uuid4(), "Dr. Alonso", "Felinos"),
    )
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    repo = FakeRepository([appointment], [vet])
    session = FakeSession()

    try:
        assign_appointment(appointment.id, vet.id, repo, session)
    except Exception as e:
        assert e.args[0] == "Appointment already assigned"

def test_assign_appointment_fail_2():
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.ASSIGNED)
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    repo = FakeRepository([appointment], [vet])
    session = FakeSession()

    try:
        assign_appointment(appointment.id, vet.id, repo, session)
    except Exception as e:
        assert e.args[0] == "Appointment is not pending"


def test_assign_appointment_fail_3():
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.PENDING)
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    repo = FakeRepository([appointment], [vet])
    session = FakeSession()

    try:
        assign_appointment(appointment.id, uuid4(), repo, session)
    except Exception as e:
        assert e.args[0] == "Vet not found"


def test_assign_appointment_fail_4():
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.PENDING)
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    repo = FakeRepository([appointment], [vet])
    session = FakeSession()

    try:
        assign_appointment(uuid4(), vet.id, repo, session)
    except Exception as e:
        assert e.args[0] == "Appointment not found"
