from abc import ABC, abstractmethod
from domain.entities import Pet, Appointment
from datetime import datetime
from uuid import UUID

class AbstractRepository(ABC):
    @abstractmethod
    def add_pet(self, pet: Pet) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def get_pets(self) -> list[Pet]:
        raise NotImplementedError
    
    @abstractmethod
    def get_pet(self, id: UUID) -> Pet:
        raise NotImplementedError
    
    @abstractmethod
    def add_appointment(self, appointment: Appointment) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def get_appointments_by_date(self, date: datetime) -> list[Appointment]:
        raise NotImplementedError
    
    @abstractmethod
    def get_appointments(self) -> list[Appointment]:
        raise NotImplementedError
    
    @abstractmethod
    def get_appointments_by_pet(self, pet_id: UUID) -> list[Appointment]:
        raise NotImplementedError