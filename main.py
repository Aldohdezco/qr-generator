from config import *
from qr_utils import generate_links, create_qr
from image_utils import load_base_image, paste_qrs_horizontal, save_image

def main():
    # 1. Generar links
    link_dc, link_wa = generate_links(BASE_LINK)

    # 2. Crear QRs 
    qr_dc = create_qr(
        link_dc,
        DISCORD_LOGO_PATH,
        QR_VERSION,
        QR_SIZE,
        QR_BORDER,
        QR_ERROR,
        LOGO_SCALE
    )

    qr_wa = create_qr(
        link_wa,
        WHATSAPP_LOGO_PATH,
        QR_VERSION,
        QR_SIZE,
        QR_BORDER,
        QR_ERROR,
        LOGO_SCALE
    )

    # 3. Cargar imagen base
    base_img = load_base_image(BASE_IMAGE_PATH)

    # 4. Pegar QRs en horizontal
    paste_qrs_horizontal(
        base_img,
        [qr_dc, qr_wa], 
        QR_START_POSITION,
        QR_SPACING
    )

    # 5. Guardar resultado
    save_image(base_img, OUTPUT_IMAGE)
    print("QRs generados con exito")

if __name__ == "__main__":
    main()
