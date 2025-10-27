from uuid import UUID
import datetime


class BaseModel:
    def __init__(self, id: UUID):
        self.id = id


class Appointment(BaseModel):
    def __init__(self, id: UUID, date: datetime.date, pet: "Pet"):
        super().__init__(id=id)
        self.date = date
        self.pet = pet


class Pet(BaseModel):
    def __init__(self, id: UUID, name: str, species: str, owner_name: str):
        super().__init__(id=id)
        self.name = name
        self.species = species
        self.owner_name = owner_name


class Vet(BaseModel):
    def __init__(self, id: UUID, name: str, specialty: str, max_appointments: int = 3):
        super().__init__(id=id)
        self.name = name
        self.specialty = specialty
        self.max_appointments = max_appointments
        self.appointments: list[Appointment] = []

    def add_appointment(self, appointment: Appointment):
        if not self.is_available():
            raise Exception("The is not available.")
        self.appointments.append(appointment)

    def is_available(self) -> bool:
        return len(self.appointments) < self.max_appointments
