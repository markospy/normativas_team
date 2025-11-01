from dataclasses import dataclass


class Event:
    pass


@dataclass(frozen=True)
class PetAdmitted(Event):
    pet_id: str
    name: str
    species: str


@dataclass(frozen=True)
class PetTreated(Event):
    pet_id: str
    treatment: str


@dataclass(frozen=True)
class PetDischarged(Event):
    pet_id: str
