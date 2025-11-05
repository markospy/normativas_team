import json
from normativas_team.katas.Chapter_11_Event_Driven.solutions.saulin18.domain.events import NewPatientEvent, AppointmentRegistered
from normativas_team.katas.Chapter_11_Event_Driven.solutions.saulin18.infrastructure.redis_adapter import publish_event, serialize_event
from normativas_team.katas.Chapter_11_Event_Driven.solutions.saulin18.infrastructure.in_memory_uow import InMemoryUnitOfWork
from normativas_team.katas.Chapter_11_Event_Driven.solutions.saulin18.application.event_handlers import handle_new_patient_external
from normativas_team.katas.Chapter_11_Event_Driven.solutions.saulin18.infrastructure.message_bus import MessageBus
from uuid import uuid4
import pytest
import redis

@pytest.fixture
def message_bus():
    bus = MessageBus()
    bus.register_event_handler(NewPatientEvent, handle_new_patient_external)
    return bus

@pytest.fixture
def uow(message_bus):
    return InMemoryUnitOfWork(message_bus)

@pytest.fixture
def redis_client():
    return redis.Redis()

def test_handle_new_patient_external(message_bus, uow):
    event = NewPatientEvent(patient_id=uuid4(), name="John Doe", species="Dog", breed="Labrador", age=5)
    

    message_bus.handle(event, uow)
    
    assert uow.is_event_processed(event.event_id)

    
def test_idempotency(message_bus, uow):
    event = NewPatientEvent(patient_id=uuid4(), name="John Doe", species="Dog", breed="Labrador", age=5)
    
    message_bus.handle(event, uow)
    first_count = len(uow.seen)

    message_bus.handle(event, uow)
    
    assert uow.is_event_processed(event.event_id)
    assert len(uow.seen) == first_count
    
def test_publish_event_to_redis(redis_client):
    event = AppointmentRegistered(patient_id=uuid4(), name="John Doe", species="Dog")
    publish_event(event)
    stored_message = redis_client.get(str(event.event_id))
    stored_data = json.loads(stored_message.decode('utf-8'))
    expected_data = serialize_event(event)
    assert stored_data == expected_data
    