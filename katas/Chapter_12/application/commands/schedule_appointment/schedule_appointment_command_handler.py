from domain.repository_interfaces import AbstractRepository
from domain.entities import Appointment
from application.commands.schedule_appointment.schedule_appointment_command import ScheduleAppointmentCommand
from datetime import timedelta


class ScheduleAppointmentCommandHandler:
    def __init__(self, repository: AbstractRepository):
        self.repository = repository
        
    def execute(self, command: ScheduleAppointmentCommand) -> Appointment:
        pet = self.repository.get_pet(command.pet_id)
        if not pet:
            raise ValueError("Pet not found")
        
        existing_appointments = self.repository.get_appointments_by_pet(command.pet_id)
        appointment_start = command.date_time
        appointment_end = appointment_start + timedelta(minutes=command.duration)
        
        for existing_appointment in existing_appointments:
            existing_start = existing_appointment.date_time
            existing_end = existing_start + timedelta(minutes=existing_appointment.duration)
           
            if not (appointment_end <= existing_start or appointment_start >= existing_end):
                raise ValueError(f"Cannot schedule appointment: conflict with existing appointment at {existing_start}")
        
        appointment = Appointment.create(pet, command.date_time, command.duration, command.motive)
        self.repository.add_appointment(appointment)
        return appointment