class Patient:
    def __init__(self, patient_id, name, age, phone):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.phone = phone

        self.token = None
        self.status = "WAITING"
        self.alert_sent = False

    def display(self):
        print("\n-----------------------------")
        print("Patient ID :", self.patient_id)
        print("Name       :", self.name)
        print("Age        :", self.age)
        print("Phone      :", self.phone)
        print("Token      :", self.token)
        print("Status     :", self.status)
        print("-----------------------------")