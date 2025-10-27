from uuid import uuid4
from datetime import date

from domain.models import Pet, Visit
from infrastructure.repositories import InMemoryPetRepository



def test_add_and_get_pet():
    repo = InMemoryPetRepository()
    id = uuid4()
    pet = Pet(id, "Luna", "Gato", "Marcos", [])
    pet.add_visit(Visit(uuid4(), date.today(), "Vacunación", "Dra. Paula"))

    repo.add(pet)
    retrieved = repo.get(id)

    assert retrieved.name == "Luna"
    assert retrieved.visits[0].reason == "Vacunación"


def test_list_pets():
    repo = InMemoryPetRepository()
    pet1 = Pet(uuid4(), "Luna", "Gato", "Marcos", [])
    pet2 = Pet(uuid4(), "Pepita", "Perro", "Marcos", [])
    pet3 = Pet(uuid4(), "Pepona", "Perro", "Marcos", [])

    repo.add(pet1)
    repo.add(pet2)
    repo.add(pet3)

    pets = repo.list()

    assert len(pets) == 3
    assert pets[0].name == "Luna"
    assert pets[1].name == "Pepita"
    assert pets[2].name == "Pepona"
