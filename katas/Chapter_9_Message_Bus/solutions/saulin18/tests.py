
from typing import Any
from uuid import UUID


from normativas_team.katas.Chapter_9_Message_Bus.solutions.saulin18.domain.entities import Pet, PetStatus
from normativas_team.katas.Chapter_9_Message_Bus.solutions.saulin18.domain.domain_events import (
    PetAdmitted,
    PetTreated,
    PetDischarged,
    Event,
)
from normativas_team.katas.Chapter_9_Message_Bus.solutions.saulin18.infrastructure.message_bus import MessageBus
from normativas_team.katas.Chapter_9_Message_Bus.solutions.saulin18.infrastructure.in_memory_uow import InMemoryUnitOfWork
from normativas_team.katas.Chapter_9_Message_Bus.solutions.saulin18.application.handlers import (
    handle_pet_admitted,
    handle_pet_treated,
    handle_pet_discharged,
)

def test_handle_pet_discharged_changes_status():

    bus = MessageBus()
    uow = InMemoryUnitOfWork(bus)
    
   
    pet_id = UUID(int=1)
    pet = Pet(id=pet_id, name="Luna", species="Perro")
    pet.admit()
    pet.treat("Vacunación")
    uow.register(pet)
  
    event = PetDischarged(pet_id=str(pet_id))
    handle_pet_discharged(event, uow)
    
    assert pet.status == PetStatus.DISCHARGED


def test_message_bus_handles_event_with_uow(): 
    bus = MessageBus()
    bus.register(PetAdmitted, handle_pet_admitted)
    
    uow = InMemoryUnitOfWork(bus)
    
    event = PetAdmitted(pet_id=str(UUID(int=1)), name="Luna", species="Perro")
    bus.handle(event, uow)
    
    assert len(uow.seen) == 1
    assert uow.seen[0].name == "Luna"


def test_uow_commit_publishes_events_through_bus():
   
    received_events = []
    
    def capture_handler(event: Event, uow: Any) -> None:
        received_events.append(event)
        handle_pet_admitted(event, uow)
    
    bus = MessageBus()
    bus.register(PetAdmitted, capture_handler)
    
    uow = InMemoryUnitOfWork(bus)
   
    pet = Pet(id=None, name="Luna", species="Perro")
    pet.admit()
    uow.register(pet)
    
    uow.commit()
    
    assert uow.committed is True
    assert len(received_events) > 0
    assert any(isinstance(e, PetAdmitted) for e in received_events)
    assert len(pet.events) == 0  


def test_events_in_cascade():
    events_handled = []
    
    def capture_admitted(event: PetAdmitted, uow: Any) -> None:
        events_handled.append(("admitted", event))
        handle_pet_admitted(event, uow)
    
    bus = MessageBus()
    bus.register(PetAdmitted, capture_admitted)
    
    uow = InMemoryUnitOfWork(bus)
    
  
    event = PetAdmitted(pet_id=str(UUID(int=1)), name="Luna", species="Perro")
    bus.handle(event, uow)
    
    assert len(events_handled) >= 1


def test_pet_lifecycle_complete():
    handled_events = []
    
    def track_admitted(event: PetAdmitted, uow: Any) -> None:
        handled_events.append(("admitted", event))
        handle_pet_admitted(event, uow)
    
    def track_treated(event: PetTreated, uow: Any) -> None:
        handled_events.append(("treated", event))
        handle_pet_treated(event, uow)
    
    def track_discharged(event: PetDischarged, uow: Any) -> None:
        handled_events.append(("discharged", event))
        handle_pet_discharged(event, uow)
    
    bus = MessageBus()
    bus.register(PetAdmitted, track_admitted)
    bus.register(PetTreated, track_treated)
    bus.register(PetDischarged, track_discharged)
    
    uow = InMemoryUnitOfWork(bus)
    
  
    pet_id = UUID(int=1)
    event = PetAdmitted(pet_id=str(pet_id), name="Luna", species="Perro")
    bus.handle(event, uow)
    
  
    assert len(uow.seen) == 1
    pet = uow.seen[0]
    assert isinstance(pet, Pet)
    assert pet.name == "Luna"
    assert pet.status == PetStatus.ADMITTED
    
    
    treat_event = PetTreated(pet_id=str(pet_id), treatment="Vacunación")
    bus.handle(treat_event, uow)
    
    assert pet.status == PetStatus.TREATED
    assert "Vacunación" in pet.treatments
    
    discharge_event = PetDischarged(pet_id=str(pet_id))
    bus.handle(discharge_event, uow)
    
    assert pet.status == PetStatus.DISCHARGED
    
   
    assert len([e for e in handled_events if e[0] == "admitted"]) >= 1
    assert len([e for e in handled_events if e[0] == "treated"]) == 1
    assert len([e for e in handled_events if e[0] == "discharged"]) == 1





