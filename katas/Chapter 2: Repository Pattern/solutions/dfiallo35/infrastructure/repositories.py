from uuid import UUID

from domain.models import Pet
from infrastructure.interfaces import AbstractRepository



class InMemoryPetRepository(AbstractRepository):
    def __init__(self):
        self._pets = {}

    def add(self, pet: Pet):
        self._pets[pet.id] = pet

    def get(self, pet_id: UUID) -> Pet:
        return self._pets.get(pet_id)

    def list(self) -> list[Pet]:
        return list(self._pets.values())
