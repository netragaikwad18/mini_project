import qrcode
image=qrcode.make("https://www.bitm.edu.in/")
image.save("simple_qr.png")
image.show()

#level 2
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data("https://github.com/")
qr.make(fit=True)



