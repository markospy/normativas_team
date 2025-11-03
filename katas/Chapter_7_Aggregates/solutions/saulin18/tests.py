from domain.models import Patient, Appointment, AppointmentStatus
from domain.patient_abstract_repository import PatientAbstractRepository
from in_memory_patient_repository import InMemoryPatientRepository
from datetime import datetime, timedelta
import pytest


@pytest.fixture
def patient_repository() -> PatientAbstractRepository:
    return InMemoryPatientRepository(populates_repository())


def populates_patients_with_appointments(patient: Patient, delay: int = 0, status: AppointmentStatus = AppointmentStatus.SCHEDULED) -> Patient:
    return Patient(patient.id, patient.name, [
        Appointment(date=datetime.now() + timedelta(days=delay), reason="Appointment 1", status=status),
        Appointment(date=datetime.now() + timedelta(days=delay), reason="Appointment 2", status=status),
    ])

def populates_repository() -> list[Patient]:
    return [
        populates_patients_with_appointments(Patient(1, "John Doe"), status=AppointmentStatus.SCHEDULED),
        populates_patients_with_appointments(Patient(2, "Jane Doe"), status=AppointmentStatus.PENDING),
        populates_patients_with_appointments(Patient(3, "John Smith"), status=AppointmentStatus.CANCELLED),
        Patient(4, "Jane Smith"),
    ]



def test_get_patient_by_id(patient_repository):
    patient = patient_repository.get(1)
    assert patient.id == 1
    assert patient.name == "John Doe"
    assert len(patient.get_appointments()) == 2
    assert patient.get_appointments()[0].status == AppointmentStatus.SCHEDULED


def test_list_patients(patient_repository):
    patients = patient_repository.list()
    assert len(patients) == 4
    assert patients[0].id == 1
    assert patients[0].name == "John Doe"
    assert len(patients[0].get_appointments()) == 2

def test_schedule_appointment_through_patient(patient_repository):
    appointment_today = Appointment(date=datetime.now(), reason="Appointment today", status=AppointmentStatus.PENDING)
    patient_without_appointments_today = patient_repository.get(4)
    patient_without_appointments_today.schedule_appointment(appointment_today.date, appointment_today.reason)
    assert len(patient_without_appointments_today.get_appointments()) == 1
    assert patient_without_appointments_today.get_appointments()[0].status == AppointmentStatus.PENDING
    assert patient_without_appointments_today.get_appointments()[0].date == appointment_today.date
    assert patient_without_appointments_today.get_appointments()[0].reason == appointment_today.reason

def test_schedule_appointment_through_patient_with_too_many_appointments(patient_repository):
    appointment_today = Appointment(date=datetime.now(), reason="Appointment today", status=AppointmentStatus.PENDING)
    patient_with_appointments_today = patient_repository.get(1)

    with pytest.raises(ValueError):
          patient_with_appointments_today.schedule_appointment(appointment_today.date, appointment_today.reason)
          
def test_cancel_appointment_through_patient(patient_repository):
    today = datetime.now()
    patient_with_appointment_today = patient_repository.get(1)
    patient_with_appointment_today.cancel_appointment(today)
    assert len(patient_with_appointment_today.get_appointments()) == 1
    