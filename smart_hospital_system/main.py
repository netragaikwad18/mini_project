from appointment import AppointmentSystem
from hospital_queue import HospitalQueue
from alert_system import AlertSystem
import time


# Create objects

appointment_system = AppointmentSystem()
hospital_queue = HospitalQueue()
alert_system = AlertSystem()


def book_appointment():

    patient = appointment_system.create_appointment()

    hospital_queue.add_patient(patient)

    # Generate QR code

    alert_system.generate_qr(patient)

    print("\n================================")
    print("APPOINTMENT SUCCESSFUL")
    print("================================")

    print("Patient Name :", patient.name)
    print("Patient ID   :", patient.patient_id)
    print("Token Number :", patient.token)

    print(
        "\nPatient can now go outside "
        "and wait for the alert."
    )

    return patient


def mark_patient_outside():

    try:
        token = int(input("\nEnter patient token: "))

        patient = hospital_queue.find_patient(token)

        if patient is None:
            print("Patient not found.")
            return

        hospital_queue.mark_outside(token)

        print(
            f"\nPatient {patient.name} can "
            f"wait outside the hospital."
        )

    except ValueError:
        print("Please enter a valid token.")


def check_patient_status():

    try:

        token = int(
            input("\nEnter your token number: ")
        )

        patient = hospital_queue.find_patient(token)

        if patient is None:
            print("Patient not found.")
            return

        position = hospital_queue.patients_before(token)

        print("\n========== PATIENT STATUS ==========")

        print("Name   :", patient.name)
        print("Token  :", patient.token)
        print("Status :", patient.status)

        print(
            "Patients before you:",
            position
        )

        print("====================================")

        # 2 patient alert

        if position == 2:

            if not patient.alert_sent:

                alert_system.two_patient_alert(
                    patient
                )

                patient.alert_sent = True

        # 1 patient alert

        elif position == 1:

            alert_system.one_patient_alert(
                patient
            )

        # Patient's turn

        elif position == 0:

            alert_system.turn_alert(
                patient
            )

        else:

            print(
                f"\nYou have {position} "
                f"patients before you."
            )

    except ValueError:

        print("Please enter a valid token.")


def call_next_patient():

    patient = hospital_queue.call_next_patient()

    if patient:

        alert_system.turn_alert(patient)


def show_queue():

    hospital_queue.show_queue()


def main():

    while True:

        print("\n")
        print("======================================")
        print(" SMART HOSPITAL APPOINTMENT SYSTEM")
        print("======================================")

        print("1. Book Appointment")
        print("2. Patient Go Outside")
        print("3. Check Patient Status")
        print("4. Call Next Patient")
        print("5. Show Hospital Queue")
        print("6. Exit")

        choice = input(
            "\nEnter your choice: "
        )

        if choice == "1":

            book_appointment()

        elif choice == "2":

            mark_patient_outside()

        elif choice == "3":

            check_patient_status()

        elif choice == "4":

            call_next_patient()

        elif choice == "5":

            show_queue()

        elif choice == "6":

            print(
                "\nThank you for using "
                "Smart Hospital Appointment System."
            )

            break

        else:

            print("\nInvalid choice.")

        time.sleep(1)


if __name__ == "__main__":
    main()