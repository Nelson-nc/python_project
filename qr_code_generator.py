import qrcode

data = input("Enter the Text or Url: ").strip()
filename = input("Enter the file name: ").strip()

qr = qrcode.QRCode(box_size=6, border=4)
qr.add_data(data)

image = qr.make_image(fill_color="black", back_color="white")
image.save(filename)
