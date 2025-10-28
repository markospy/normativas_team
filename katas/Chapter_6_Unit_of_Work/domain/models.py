class Pet:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.appointments = []

    def add_appointment(self, appointment):
        self.appointments.append(appointment)


class Appointment:
    def __init__(self, id, pet_id, motive):
        self.id = id
        self.pet_id = pet_id
        self.motive = motive