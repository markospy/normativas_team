from uuid import UUID
from enum import Enum


class BaseModel:
    def __init__(self, id: UUID):
        self.id = id


class Pet(BaseModel):
    def __init__(self, id: UUID, name: str):
        super().__init__(id)
        self.name = name
        self.consults = []
    
    def add_consult(self, consult: "Consult"):
        self.consults.append(consult)


class Consult(BaseModel):
    def __init__(self, id: UUID, pet_id: UUID, reason: str):
        super().__init__(id)
        self.pet_id = pet_id
        self.reason = reason
