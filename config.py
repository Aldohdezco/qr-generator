from pathlib import Path
import qrcode

BASE_DIR = Path(__file__).resolve().parent

BASE_LINK = "https://link.buap.pro/fcc1"

QR_VERSION = 5
QR_SIZE = 24 #35 = 1600px
QR_BORDER = 4
QR_ERROR = qrcode.constants.ERROR_CORRECT_Q
LOGO_SCALE = 0.25

BASE_IMAGE_PATH = BASE_DIR / "base.png"
DISCORD_LOGO_PATH = BASE_DIR / "discord.png"
WHATSAPP_LOGO_PATH = BASE_DIR / "whatsapp.png"
OUTPUT_IMAGE = BASE_DIR / "resultado.png"

QR_START_POSITION = (100, 200)
QR_SPACING = 300
