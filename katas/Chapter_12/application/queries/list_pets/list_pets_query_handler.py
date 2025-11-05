from domain.repository_interfaces import AbstractRepository
from domain.entities import Pet


class ListPetsQueryHandler:
    def __init__(self, repository: AbstractRepository):
        self.repository = repository
        
    def execute(self) -> list[Pet]:
            return self.repository.get_pets()