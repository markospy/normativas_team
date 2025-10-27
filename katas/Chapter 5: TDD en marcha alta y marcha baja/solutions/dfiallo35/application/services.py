from uuid import UUID


def assign_appointment(appointment_id: UUID, vet_id: UUID, repo, session):
    try:
        appointment = repo.get_appointment(appointment_id)
    except Exception as e:
        raise Exception("Appointment not found")
    try:
        vet = repo.get_vet(vet_id)
    except Exception as e:
        raise Exception("Vet not found")

    appointment.assign(vet)
    session.commit()
