from domain.patient_abstract_repository import PatientAbstractRepository
from domain.models import Patient

class InMemoryPatientRepository(PatientAbstractRepository):

    def __init__(self, patients: list[Patient]):
        self.patients = {patient.id: patient for patient in patients}
    
    def add(self, patient: Patient) -> None:
        self.patients[patient.id] = patient
    
    def get(self, id: int) -> Patient:
        return self.patients.get(id)
    
    def list(self) -> list[Patient]:
        return list(self.patients.values())