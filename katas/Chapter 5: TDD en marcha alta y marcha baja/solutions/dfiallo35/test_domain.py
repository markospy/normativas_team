from uuid import uuid4

from domain.models import Appointment, Vet, AppointmentStatus


def test_appointment_assign():
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.PENDING)

    appointment.assign(vet)

    assert appointment.status == AppointmentStatus.ASSIGNED
    assert appointment.vet == vet


def test_appointment_assign_fail_1():
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.PENDING, vet)

    try:
        appointment.assign(vet)
    except Exception as e:
        assert e.args[0] == "Appointment already assigned"


def test_appointment_assign_fail_2():
    vet = Vet(uuid4(), "Dr. López", "Felinos")
    appointment = Appointment(uuid4(), "2025-10-19", AppointmentStatus.ASSIGNED)

    try:
        appointment.assign(vet)
    except Exception as e:
        assert e.args[0] == "Appointment is not pending"
