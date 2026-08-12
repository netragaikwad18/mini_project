import pyttsx3
import qrcode
import os


class AlertSystem:

    def __init__(self):

        # Windows speech engine
        self.engine = pyttsx3.init("sapi5")

        # Voice speed
        self.engine.setProperty("rate", 150)

        # Volume: 0.0 to 1.0
        self.engine.setProperty("volume", 1.0)

        # Print available voices
        voices = self.engine.getProperty("voices")

        if voices:
            self.engine.setProperty("voice", voices[0].id)

        # Create QR folder
        if not os.path.exists("qr_codes"):
            os.makedirs("qr_codes")

    def bot(self, text):

        print("\n================================")
        print("🔊 VOICE ALERT")
        print(text)
        print("================================")

        try:

            self.engine.say(text)
            self.engine.runAndWait()

        except Exception as e:

            print("Voice Error:", e)

    def two_patient_alert(self, patient):

        message = (
            f"Hello {patient.name}. "
            f"Your turn is coming soon. "
            f"Only two patients are before you. "
            f"Please get ready and return to the hospital."
        )

        self.bot(message)

    def one_patient_alert(self, patient):

        message = (
            f"Hello {patient.name}. "
            f"Only one patient is before you. "
            f"Please come inside the hospital."
        )

        self.bot(message)

    def turn_alert(self, patient):

        message = (
            f"Attention {patient.name}. "
            f"Your token number {patient.token} is now called. "
            f"Please proceed to the doctor."
        )

        self.bot(message)

    def generate_qr(self, patient):

        text = (
            f"Hospital Appointment\n"
            f"Patient ID: {patient.patient_id}\n"
            f"Name: {patient.name}\n"
            f"Token: {patient.token}\n"
            f"Status: {patient.status}"
        )

        img = qrcode.make(text)

        filename = (
            f"qr_codes/token_{patient.token}.png"
        )

        img.save(filename)

        print("\nQR code generated successfully.")
        print("QR file:", filename)

        return filename