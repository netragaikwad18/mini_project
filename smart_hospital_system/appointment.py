from patient import Patient


class AppointmentSystem:

    def __init__(self):
        self.patient_id_counter = 1

    def create_appointment(self):
        print("\n===== BOOK APPOINTMENT =====")

        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        phone = input("Enter phone number: ")

        patient = Patient(
            self.patient_id_counter,
            name,
            age,
            phone
        )

        self.patient_id_counter += 1

        return patient