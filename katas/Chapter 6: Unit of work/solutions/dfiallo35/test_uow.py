from uuid import uuid4
from service_layer.unit_of_work import InMemoryUnitOfWork
from domain.models import Pet
from service_layer.handlers import register_consult


def test_commit_guarda_cambios():
    uow = InMemoryUnitOfWork()
    pet = Pet(id=uuid4(), name="Luna")
    uow.pets.add(pet)

    register_consult(pet.id, "Vacunación", uow)

    assert uow.committed is True
    assert len(pet.consults) == 1


def test_rollback_revierte_cambios():
    uow = InMemoryUnitOfWork()
    pet = Pet(id=uuid4(), name="Luna")
    uow.pets.add(pet)

    try:
        register_consult(999, "Desparasitación", uow)
    except ValueError:
        pass

    assert uow.committed is False
    assert len(pet.consults) == 0
