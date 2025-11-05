from dataclasses import dataclass

@dataclass(frozen=True)
class AddPetCommand:
    name: str
    species: str