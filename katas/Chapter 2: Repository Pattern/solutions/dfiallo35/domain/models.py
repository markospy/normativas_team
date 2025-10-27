from uuid import UUID
import datetime


class BaseModel:
    def __init__(self, id: UUID):
        self.id = id


class Visit(BaseModel):
    def __init__(self, id: UUID, date: datetime.date, reason: str, veterinarian_name: str):
        super().__init__(id=id)
        self.date = date
        self.reason = reason
        self.veterinarian_name = veterinarian_name


class Pet(BaseModel):
    def __init__(self, id: UUID, name: str, species: str, owner_name: str, visits: list[Visit]):
        super().__init__(id=id)
        self.name = name
        self.species = species
        self.owner_name = owner_name
        self.visits = visits

    def add_visit(self, visit: Visit):
        self.visits.append(visit)
