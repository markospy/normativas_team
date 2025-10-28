from uuid import uuid4
from domain.models import Consult


def register_consult(pet_id, reason, uow):
    pet = uow.pets.get(pet_id)
    if not pet:
        raise ValueError("Pet not found")

    consult = uow.consults.add(
        Consult(id=uuid4(), pet_id=pet_id, reason=reason)
    )
    pet.add_consult(consult)
    uow.commit()
