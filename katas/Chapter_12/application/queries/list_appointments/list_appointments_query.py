from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class ListAppointmentsQuery:
    date: datetime | None = None