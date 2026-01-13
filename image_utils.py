from PIL import Image


def load_base_image(path: str) -> Image.Image:
    return Image.open(path).convert("RGBA")


def paste_qrs_horizontal(
    base_image: Image.Image,
    qr_images: list,
    start_position: tuple,
    spacing: int
) -> None:

    x, y = start_position

    for qr in qr_images:
        base_image.paste(qr, (x, y), qr)
        x += qr.size[0] + spacing


def save_image(image: Image.Image, output_path: str) -> None:
    image.save(output_path)
