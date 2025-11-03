
from infrastructure.inmemory_uow import InMemoryUnitOfWork
from service_layer.handlers import register_pet_appointment
from domain.models import Pet
from uuid import uuid4
from pytest import fixture


@fixture
def uow():
    return InMemoryUnitOfWork()

@fixture
def pet():
    return Pet(id=uuid4(), name="Luna")

def test_commit_guarda_cambios(uow, pet):
    uow.pets.add(pet)
    try:
        register_pet_appointment(pet.id, "Vacunación", uow)
    except ValueError:
        pass
    uow.commit()    
    assert uow.committed is True
    assert len(pet.appointments) == 1


def test_rollback_revierte_cambios(uow, pet):
    uow.pets.add(pet)
    try:
        register_pet_appointment(999, "Desparasitación", uow)
    except ValueError:
        pass 
    assert uow.committed is False
    assert len(pet.appointments) == 0