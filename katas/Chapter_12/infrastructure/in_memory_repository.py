from domain.repository_interfaces import AbstractRepository
from domain.entities import Pet, Appointment
from datetime import datetime
from uuid import UUID

class InMemoryRepository(AbstractRepository):
    def __init__(self):
        self.pets = {}
        self.appointments = {}
    
    def add_pet(self, pet: Pet) -> None:
        self.pets[pet.id] = pet
    
    def get_pets(self) -> list[Pet]:
        return list(self.pets.values())
    
    def get_pet(self, id: UUID) -> Pet:
        return self.pets.get(id)
    
    def add_appointment(self, appointment: Appointment) -> None:
        self.appointments[appointment.id] = appointment
    
    def get_appointments_by_date(self, date: datetime) -> list[Appointment]:
        return [appointment for appointment in self.appointments.values() if appointment.date_time.date() == date.date()]
    
    def get_appointments(self) -> list[Appointment]:
        return list(self.appointments.values())
    
    def get_appointments_by_pet(self, pet_id: UUID) -> list[Appointment]:
        return [appointment for appointment in self.appointments.values() if appointment.pet.id == pet_id]