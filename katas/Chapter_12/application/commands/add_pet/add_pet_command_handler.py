from domain.repository_interfaces import AbstractRepository
from domain.entities import Pet
from application.commands.add_pet.add_pet_command import AddPetCommand


class AddPetCommandHandler:
    def __init__(self, repository: AbstractRepository):
        self.repository = repository
        
    def execute(self, command: AddPetCommand) -> None:
        pet = Pet.create(command.name, command.species)
        self.repository.add_pet(pet)