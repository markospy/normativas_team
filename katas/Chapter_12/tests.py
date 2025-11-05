import pytest
from datetime import datetime

from infrastructure.in_memory_repository import InMemoryRepository
from application.commands.add_pet.add_pet_command import AddPetCommand
from application.commands.add_pet.add_pet_command_handler import AddPetCommandHandler
from application.commands.schedule_appointment.schedule_appointment_command import ScheduleAppointmentCommand
from application.commands.schedule_appointment.schedule_appointment_command_handler import ScheduleAppointmentCommandHandler
from application.queries.list_appointments.list_appointments_query import ListAppointmentsQuery
from application.queries.list_appointments.list_appointments_query_handler import ListAppointmentsQueryHandler


@pytest.fixture
def repository():
    return InMemoryRepository()


@pytest.fixture
def add_pet_handler(repository):
    return AddPetCommandHandler(repository)


@pytest.fixture
def schedule_appointment_handler(repository):
    return ScheduleAppointmentCommandHandler(repository)


@pytest.fixture
def list_appointments_handler(repository):
    return ListAppointmentsQueryHandler(repository)


def test_agregar_mascota(add_pet_handler, repository):
    command = AddPetCommand(name="Max", species="Perro")
    add_pet_handler.execute(command)
    
    pets = repository.get_pets()
    assert len(pets) == 1
    assert pets[0].name == "Max"
    assert pets[0].species == "Perro"


def test_agendar_cita(add_pet_handler, schedule_appointment_handler, repository):
    pet_command = AddPetCommand(name="Max", species="Perro")
    add_pet_handler.execute(pet_command)
    pet = repository.get_pets()[0]
    
    appointment_date = datetime(2024, 1, 15, 10, 0)
    appointment_command = ScheduleAppointmentCommand(
        pet_id=pet.id,
        date_time=appointment_date,
        duration=30,
        motive="Consulta general"
    )
    appointment = schedule_appointment_handler.execute(appointment_command)
    
    assert appointment is not None
    assert appointment.pet.id == pet.id
    assert appointment.date_time == appointment_date
    assert appointment.duration == 30
    assert appointment.motive == "Consulta general"
    
    appointments = repository.get_appointments()
    assert len(appointments) == 1
    assert appointments[0].id == appointment.id


def test_listar_citas_por_fecha(add_pet_handler, schedule_appointment_handler, list_appointments_handler, repository):

    pet_command = AddPetCommand(name="Max", species="Perro")
    add_pet_handler.execute(pet_command)
    pet = repository.get_pets()[0]
    
 
    date1 = datetime(2024, 1, 15, 10, 0)
    date2 = datetime(2024, 1, 16, 10, 0)
    
    command1 = ScheduleAppointmentCommand(
        pet_id=pet.id,
        date_time=date1,
        duration=30,
        motive="Consulta día 15"
    )
    schedule_appointment_handler.execute(command1)
    
    command2 = ScheduleAppointmentCommand(
        pet_id=pet.id,
        date_time=date2,
        duration=30,
        motive="Consulta día 16"
    )
    schedule_appointment_handler.execute(command2)
    

    query = ListAppointmentsQuery(date=date1)
    appointments = list_appointments_handler.execute(query)

    assert len(appointments) == 1
    assert appointments[0].date_time.date() == date1.date()
    assert appointments[0].motive == "Consulta día 15"
