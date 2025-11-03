
import redis
import json

from pydantic import BaseModel

from ..domain.interfaces import IUnitOfWork
from ..domain.events import NewPatientEvent, Event
from dataclasses import is_dataclass, asdict
from uuid import UUID

def serialize_event(event: Event) -> dict:
  
    
    def convert_uuids(obj):
        if isinstance(obj, UUID):
            return str(obj)
        elif isinstance(obj, dict):
            return {k: convert_uuids(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [convert_uuids(item) for item in obj]
        return obj
    
    if isinstance(event, BaseModel):
        data = event.model_dump()
    elif is_dataclass(event):
        data = asdict(event)
    else:
        data = event.__dict__
    return convert_uuids(data)

def subscribe_to_events(message_bus, uow: IUnitOfWork, channel: str = 'new_patient'):
    r = redis.Redis()
    pubsub = r.pubsub()
    pubsub.subscribe(channel)
    
    for message in pubsub.listen():
        if message['type'] == 'message':
            new_patient_event = NewPatientEvent(**json.loads(message['data']))
            if not uow.is_event_processed(new_patient_event.event_id):
                message_bus.handle(new_patient_event, uow)
                uow.mark_event_as_processed(new_patient_event.event_id)


def publish_event(event: Event, channel: str = 'patient_events'):
    r = redis.Redis()
    message = json.dumps(serialize_event(event))
    r.publish(channel, message)
    r.set(str(event.event_id), message)



