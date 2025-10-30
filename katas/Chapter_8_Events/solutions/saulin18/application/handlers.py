
from ..domain.domain_events import AppointmentCreatedEvent


def notify_owner(event: AppointmentCreatedEvent) -> None:
    print(f"Enviando recordatorio al dueño de {event.message.pet}")

def add_loyalty_points(event: AppointmentCreatedEvent) -> None:
    print(f"Sumando puntos para {event.message.pet}")