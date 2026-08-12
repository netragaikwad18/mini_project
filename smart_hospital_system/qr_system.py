import qrcode, pyttsx3
import qrcode
import os


def generate_qr(text, token):

    if not os.path.exists("qr_codes"):
        os.makedirs("qr_codes")

    filename = f"qr_codes/token_{token}.png"

    img = qrcode.make(text)

    img.save(filename)

    print("\nQR Code generated:")
    print(filename)

    return filename