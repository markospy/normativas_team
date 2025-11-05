from datetime import datetime
from uuid import UUID, uuid4
import uuid

class Pet:    
    def __init__(self, id: UUID | None, name: str, species: str):
        self.id = id or uuid4()
        self.name = name
        self.species = species
        
    @staticmethod
    def create(name: str, species: str):
        return Pet(uuid4(), name, species)

class Appointment:
    def __init__(self, id: UUID, pet: Pet, date_time: datetime | None = None, duration: int = 30, motive: str = ""):
        self.id = id or uuid()
        self.pet = pet
        self.date_time = date_time or datetime.now()
        self.duration = duration
        self.motive = motive
    
    @staticmethod
    def create(pet: Pet, date_time: datetime, duration: int = 30, motive: str = ""):
        return Appointment(uuid4(), pet, date_time, duration, motive)