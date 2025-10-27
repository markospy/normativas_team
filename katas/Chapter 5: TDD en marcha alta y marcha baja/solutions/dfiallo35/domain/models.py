from uuid import UUID
from enum import Enum


class AppointmentStatus(Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    ATTENDED = "attended"


class NoAvailableVet(Exception):
    pass


class BaseModel:
    def __init__(self, id: UUID):
        self.id = id


class Vet(BaseModel):
    def __init__(self, id: UUID, name: str, specialty: str):
        super().__init__(id)
        self.name = name
        self.specialty = specialty


class Appointment(BaseModel):
    def __init__(self, id: UUID, date: str, status: AppointmentStatus, vet: Vet = None):
        super().__init__(id)
        self.date = date
        self.status = status
        self.vet = vet
    

    def assign(self, vet: Vet):
        if self.status != AppointmentStatus.PENDING:
            raise Exception("Appointment is not pending")
        
        if self.vet is not None:
            raise Exception("Appointment already assigned")
        
        self.vet = vet
        self.status = AppointmentStatus.ASSIGNED

