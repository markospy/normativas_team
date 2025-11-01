from typing import Any

from ..domain.domain_events import PetAdmitted, PetTreated, PetDischarged
from ..domain.entities import PetStatus
from ..domain.entities import Pet
from uuid import UUID

def handle_pet_admitted(event: PetAdmitted, uow: Any) -> None:
    # Verificar si la mascota ya existe
    for obj in uow.seen:
        if hasattr(obj, 'id') and str(obj.id) == event.pet_id:
            return  # La mascota ya está registrada

    
    pet = Pet(
        id=UUID(event.pet_id),
        name=event.name,
        species=event.species
    )
    pet.status = PetStatus.ADMITTED
    uow.register(pet)


def handle_pet_treated(event: PetTreated, uow: Any) -> None:
    for obj in uow.seen:
        if hasattr(obj, 'id') and str(obj.id) == event.pet_id:
            if event.treatment not in obj.treatments:
                obj.treatments.append(event.treatment)
            obj.status = PetStatus.TREATED
            break


def handle_pet_discharged(event: PetDischarged, uow: Any) -> None:
    for obj in uow.seen:
        if hasattr(obj, 'id') and str(obj.id) == event.pet_id:
            obj.status = PetStatus.DISCHARGED
            break
 