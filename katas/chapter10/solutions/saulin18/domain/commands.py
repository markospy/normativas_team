from dataclasses import dataclass

class Command:
    pass

@dataclass
class RegisterAppointment(Command):
    patient_id: str
    date: str
    reason: str

@dataclass
class CancelAppointment(Command):
    appointment_id: str
    reason: str