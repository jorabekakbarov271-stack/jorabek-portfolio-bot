import os
from dotenv import load_dotenv

load_dotenv()

# --- Bot ---
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# --- Aloqa ma'lumotlari ---
OWNER_USERNAME = os.getenv("OWNER_USERNAME", "your_username")
OWNER_PHONE = os.getenv("OWNER_PHONE", "+998901234567")
OWNER_EMAIL = os.getenv("OWNER_EMAIL", "your_email@example.com")

# --- Ijtimoiy tarmoqlar ---
INSTAGRAM_URL = os.getenv("INSTAGRAM_URL", "https://instagram.com/your_username")
LINKEDIN_URL = os.getenv("LINKEDIN_URL", "https://linkedin.com/in/your_username")
GITHUB_URL = os.getenv("GITHUB_URL", "https://github.com/your_username")
TELEGRAM_CHANNEL_URL = os.getenv("TELEGRAM_CHANNEL_URL", "https://t.me/your_channel")

# --- Fayllar joylashuvi ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CV_FILE_PATH = os.path.join(DATA_DIR, "cv", "Jorabek_Akbarov_CV.pdf")
GALLERY_DIR = os.path.join(DATA_DIR, "gallery")
CERTIFICATES_DIR = os.path.join(DATA_DIR, "certificates")
