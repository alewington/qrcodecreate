
# requires module qrcode[PIL] from PIP or Conda etc...
import qrcode
from pathlib import Path
import re

qr = qrcode.QRCode(
    version=1,
    # error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)


def text_clean(dirty_text) -> str:
    salt = Path(dirty_text).stem
    clean_text = salt
    return clean_text


def text_url(dirty_text) -> str:
    pattern = r'https?://\S+|www\.\S+'
    salt: list[str] = re.findall(pattern, dirty_text)
    clean_text = salt[0]
    return clean_text


text_convert: str = str(input("URL: ").strip())
text_convert = text_url(text_convert)

print("filename with no filetype e.g.'file' not 'file.png'")
file_name: str = str(input("Filename: ").strip())
file_name = text_clean(file_name)

qr.add_data(text_convert)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
# img = qr.make_image(back_color=(255, 195, 235), fill_color=(55, 95, 35))

type(img)
file_path: str = (f'qrcodes/{file_name}.png')

with open(file_path, 'wb') as stream:
    img.save(stream)
