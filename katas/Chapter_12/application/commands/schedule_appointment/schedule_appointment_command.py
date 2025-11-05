from datetime import datetime
from dataclasses import dataclass
from uuid import UUID

@dataclass(frozen=True)
class ScheduleAppointmentCommand:
    pet_id: UUID
    date_time: datetime
    duration: int = 30
    motive: str = ""