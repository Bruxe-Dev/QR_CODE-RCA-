import qrcode

data ="https://rca.ac.rw/"

qr = qrcode.QRCode(
    version=3,
    box_size=10,
    border=4
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image()

img.save('RCA.png')

print("QR Code Generated")