from adapters.repository import AbstractRepository
from domain.models import Consult, assign_consult, NoAvailableVet


class VetService:
    def __init__(self, vet_repo: AbstractRepository):
        self.vet_repo = vet_repo
    

    def assign_consult(self, consult: Consult, session):
        vets = self.vet_repo.list()

        try:
            vet = assign_consult(vets, consult)
            session.commit()
            return vet.name
        except NoAvailableVet as e:
            raise e
