from uuid import uuid4
from domain.models import Vet, Consult, NoAvailableVet
from adapters.repository import FakeRepository
from service_layer.services import VetService


class FakeSession:
    committed = False

    def commit(self):
        self.committed = True


def test_asigna_consulta_a_veterinario_disponible():
    vet = Vet(uuid4(), "Dra. Ana", "perro", [])
    repo = FakeRepository([vet])
    session = FakeSession()
    consult = Consult(uuid4(), "c-1", "perro")

    asignado = VetService(repo).assign_consult(consult, session)

    assert asignado == "Dra. Ana"
    assert consult.status.value == "assigned"
    assert session.committed


def test_asigna_consulta_a_veterinario_no_disponible():
    vet = Vet(uuid4(), "Dra. Ana", "perro", [])
    repo = FakeRepository([vet])
    session = FakeSession()
    consult = Consult(uuid4(), "c-1", "gato")

    try:
        VetService(repo).assign_consult(consult, session)
    except Exception as e:
        assert isinstance(e, NoAvailableVet)
        assert session.committed is False
