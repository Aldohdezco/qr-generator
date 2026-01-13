import qrcode
from PIL import Image


def generate_links(base_link: str) -> tuple:
    return base_link + "dc", base_link + "wa"


def create_qr(
    url: str,
    logo_path: str,
    version: int,
    box_size: int,
    border: int,
    error_correction,
    logo_scale: float
) -> Image.Image:

    qr = qrcode.QRCode(
        version=version,
        error_correction=error_correction,
        box_size=box_size,
        border=border
    )

    qr.add_data(url)
    qr.make(fit=True)

    qr_img = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGBA")

    logo = Image.open(logo_path).convert("RGBA")

    qr_w, qr_h = qr_img.size
    logo_size = int(qr_w * logo_scale)

    logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

    pos = ((qr_w - logo_size) // 2, (qr_h - logo_size) // 2)
    qr_img.paste(logo, pos, mask=logo)

    return qr_img
