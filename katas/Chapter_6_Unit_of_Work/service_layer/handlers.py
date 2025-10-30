from uuid import UUID
from domain.uow import AbstractUnitOfWork
from domain.models import Appointment
from uuid import uuid4
def register_pet_appointment(pet_id: UUID, motive: str, uow: AbstractUnitOfWork):
    with uow:
        pet = uow.pets.get(pet_id)
        if not pet:
            raise ValueError("Pet not found")
        appointment = Appointment(id=uuid4(), pet_id=pet_id, motive=motive)
        uow.appointments.add(appointment)
        pet.add_appointment(appointment)
        return appointment
    
