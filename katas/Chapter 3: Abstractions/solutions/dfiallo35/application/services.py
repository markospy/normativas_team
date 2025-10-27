from domain.models import Appointment, Vet
from infrastructure.interfaces import AbstractRepository


def schedule_appointment(vet_repo: AbstractRepository, appointment: Appointment) -> Vet:
    vets = vet_repo.list()
    for vet in vets:
        if vet.is_available():
            vet.add_appointment(appointment)
            return vet
    raise Exception("No available veterinaries.")
