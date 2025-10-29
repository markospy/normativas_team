import pytest
from domain_model import AppointmentRequest, Veterinarian, allocate_appointment, NoAvailableVet


def test_assigning_to_a_vet_reduces_available_slots():
    vet = Veterinarian("Dra. López", "canina", max_daily_appointments=3)
    appointment = AppointmentRequest("Marcos", "Firulais", "canina", "2025-10-18")

    vet.assign(appointment)

    assert len(vet._appointments) == 1


def test_cannot_assign_if_specialty_does_not_match():
    vet = Veterinarian("Dr. Pérez", "felina", 3)
    appointment = AppointmentRequest("Ana", "Rex", "canina", "2025-10-18")

    assert not vet.can_accept(appointment)


def test_cannot_assign_if_max_reached():
    vet = Veterinarian("Dra. Gómez", "canina", 1)
    appointment1 = AppointmentRequest("Carlos", "Toby", "canina", "2025-10-18")
    appointment2 = AppointmentRequest("Laura", "Luna", "canina", "2025-10-18")

    vet.assign(appointment1)
    assert not vet.can_accept(appointment2)


def test_allocate_chooses_vet_with_less_appointments():
    vet1 = Veterinarian("Dra. López", "canina", 2)
    vet2 = Veterinarian("Dr. Pérez", "canina", 2)

    appointment1 = AppointmentRequest("Marcos", "Firulais", "canina", "2025-10-18")
    vet1.assign(appointment1)

    appointment2 = AppointmentRequest("Ana", "Rocky", "canina", "2025-10-18")

    chosen = allocate_appointment(appointment2, [vet1, vet2])

    assert chosen == vet2
    assert len(vet2._appointments) == 1


def test_allocate_raises_if_no_vet_available():
    vet1 = Veterinarian("Dr. Castro", "felina", 1)
    appointment1 = AppointmentRequest("Ana", "Michi", "felina", "2025-10-18")
    appointment2 = AppointmentRequest("Carlos", "Pelusa", "felina", "2025-10-18")

    vet1.assign(appointment1)

    with pytest.raises(NoAvailableVet):
        allocate_appointment(appointment2, [vet1])
