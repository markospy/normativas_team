from domain.repository_interfaces import AbstractRepository
from domain.entities import Appointment
from application.queries.list_appointments.list_appointments_query import ListAppointmentsQuery
class ListAppointmentsQueryHandler:
    def __init__(self, repository: AbstractRepository):
        self.repository = repository
        
    def execute(self, query: ListAppointmentsQuery) -> list[Appointment]:
        if query.date:
            return self.repository.get_appointments_by_date(query.date)
        else:
            return self.repository.get_appointments()