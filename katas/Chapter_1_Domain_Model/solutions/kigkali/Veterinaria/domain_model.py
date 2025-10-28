
class AppointmentRequest:
    """Representa una solicitud de cita de un cliente para su mascota."""
    def __init__(self, client_name: str, pet_name: str, specialty: str, date):
        self.client_name = client_name
        self.pet_name = pet_name
        self.specialty = specialty
        self.date = date


class Veterinarian:

    def __init__(self, name: str, specialty: str, max_daily_appointments: int):
        self.name = name
        self.specialty = specialty
        self.max_daily_appointments = max_daily_appointments
        self._appointments = set()

    def can_accept(self, appointment: AppointmentRequest) -> bool:

        same_specialty = self.specialty == appointment.specialty
        has_space = len(self._appointments) < self.max_daily_appointments
        return same_specialty and has_space

    def assign(self, appointment: AppointmentRequest):

        """Asigna la cita si cumple las condiciones."""
        
        if not self.can_accept(appointment):
            raise ValueError(f"{self.name} no puede aceptar esta cita.")
        self._appointments.add(appointment)


class NoAvailableVet(Exception):

    """Excepción lanzada cuando no hay veterinarios disponibles."""
    pass


def allocate_appointment(appointment: AppointmentRequest, veterinarians: list[Veterinarian]) -> Veterinarian:
    """
    Asigna una cita al veterinario adecuado:
    - Ordena los veterinarios por menor carga de trabajo.
    - Devuelve el veterinario asignado.
    - Lanza NoAvailableVet si ninguno puede aceptarla.
    """
    sorted_vets = sorted(veterinarians, key=lambda v: len(v._appointments))
    for vet in sorted_vets:
        if vet.can_accept(appointment):
            vet.assign(appointment)
            return vet
    raise NoAvailableVet("No hay veterinarios disponibles para esta cita.")
