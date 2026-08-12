from alert_system import AlertSystem
from patient import Patient


alert = AlertSystem()

patient = Patient(
    1,
    "Saniya",
    20,
    "9876543210"
)

patient.token = 3

alert.two_patient_alert(patient)