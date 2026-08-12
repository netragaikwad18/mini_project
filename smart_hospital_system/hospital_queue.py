from collections import deque


class HospitalQueue:

    def __init__(self):
        self.queue = deque()
        self.token_counter = 1

    def add_patient(self, patient):

        patient.token = self.token_counter

        self.queue.append(patient)

        self.token_counter += 1

        print("\nPatient added to queue.")
        print("Token Number:", patient.token)

    def show_queue(self):

        print("\n========== HOSPITAL QUEUE ==========")

        if not self.queue:
            print("Queue is empty.")
            return

        for position, patient in enumerate(self.queue, start=1):

            print(
                f"Position: {position} | "
                f"Token: {patient.token} | "
                f"Name: {patient.name} | "
                f"Status: {patient.status}"
            )

        print("====================================")

    def get_position(self, token):

        for position, patient in enumerate(self.queue):

            if patient.token == token:
                return position

        return -1

    def patients_before(self, token):

        position = self.get_position(token)

        if position == -1:
            return -1

        return position

    def mark_outside(self, token):

        for patient in self.queue:

            if patient.token == token:

                patient.status = "OUTSIDE"

                print(
                    f"\nPatient {patient.name} "
                    f"is now outside the hospital."
                )

                return True

        print("Patient not found.")
        return False

    def call_next_patient(self):

        if not self.queue:
            print("\nNo patients waiting.")
            return None

        patient = self.queue.popleft()

        patient.status = "IN CONSULTATION"

        print(
            f"\nCalling Token {patient.token} - "
            f"{patient.name}"
        )

        return patient

    def find_patient(self, token):

        for patient in self.queue:

            if patient.token == token:
                return patient

        return None