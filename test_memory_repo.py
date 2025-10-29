from datetime import date
from entities import AnimalPatient, Appointment
from memory_repo import MemoryPatientRepository

def test_repository_behavior():
    repo = MemoryPatientRepository()
    apollo = AnimalPatient("A123", "Apollo", "Canine", "Lucia")
    apollo.register_appointment(Appointment(date(2025, 10, 29), "Check-up", "Dr. Smith"))
    repo.insert(apollo)

    bella = AnimalPatient("B456", "Bella", "Feline", "Hugo")
    bella.register_appointment(Appointment(date(2025, 10, 28), "Dental", "Dra. Perez"))
    repo.insert(bella)

    retrieved = repo.fetch("A123")
    assert retrieved.pet_name == "Apollo"
    assert retrieved.history[0].vet == "Dr. Smith"

    all_patients = repo.all()
    assert len(all_patients) == 2
    print("¡Pruebas exitosas! Repositorio funciona correctamente.")

if __name__ == "__main__":
    test_repository_behavior()