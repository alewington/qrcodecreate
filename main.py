# import os
import qrcode

qr = qrcode.QRCode(
    version=1,
    # error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

text_convert: str = str(input("URL: ").strip())
file_name: str = str(input("Filename(no .png at end): ").strip())

qr.add_data(text_convert)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
# img = qr.make_image(back_color=(255, 195, 235), fill_color=(55, 95, 35))
type(img)

file_path: str = (f'qrcodes/{file_name}.png')

with open(file_path, 'wb') as stream:
    img.save(stream)
