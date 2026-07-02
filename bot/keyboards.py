from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from config import (
    OWNER_USERNAME,
    INSTAGRAM_URL,
    LINKEDIN_URL,
    GITHUB_URL,
    TELEGRAM_CHANNEL_URL,
)


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Bosh sahifadagi asosiy menyu tugmalari."""
    buttons = [
        [
            InlineKeyboardButton("👤 Men haqimda", callback_data="about"),
            InlineKeyboardButton("🎓 Ta'lim", callback_data="education"),
        ],
        [
            InlineKeyboardButton("💻 Ko'nikmalar", callback_data="skills"),
            InlineKeyboardButton("🚀 Portfolio", callback_data="portfolio"),
        ],
        [
            InlineKeyboardButton("🏆 Sertifikatlar", callback_data="certificates"),
            InlineKeyboardButton("📄 CV", callback_data="cv"),
        ],
        [
            InlineKeyboardButton("📷 Galereya", callback_data="gallery"),
            InlineKeyboardButton("📞 Aloqa", callback_data="contact"),
        ],
        [InlineKeyboardButton("💬 Xabar yozish", url=f"https://t.me/{OWNER_USERNAME}")],
        [InlineKeyboardButton("🌐 Ijtimoiy tarmoqlar", callback_data="social")],
    ]
    return InlineKeyboardMarkup(buttons)


def back_keyboard() -> InlineKeyboardMarkup:
    """Bo'lim sahifalaridagi 'orqaga' tugmasi."""
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🏠 Bosh menyu", callback_data="home")]]
    )


def contact_keyboard() -> InlineKeyboardMarkup:
    """Aloqa bo'limidagi tugmalar."""
    buttons = [
        [InlineKeyboardButton("💬 Xabar yozish", url=f"https://t.me/{OWNER_USERNAME}")],
        [InlineKeyboardButton("🏠 Bosh menyu", callback_data="home")],
    ]
    return InlineKeyboardMarkup(buttons)


def social_keyboard() -> InlineKeyboardMarkup:
    """Ijtimoiy tarmoqlar bo'limidagi tugmalar."""
    buttons = [
        [InlineKeyboardButton("📷 Instagram", url=INSTAGRAM_URL)],
        [InlineKeyboardButton("💼 LinkedIn", url=LINKEDIN_URL)],
        [InlineKeyboardButton("💻 GitHub", url=GITHUB_URL)],
        [InlineKeyboardButton("📢 Telegram kanal", url=TELEGRAM_CHANNEL_URL)],
        [InlineKeyboardButton("🏠 Bosh menyu", callback_data="home")],
    ]
    return InlineKeyboardMarkup(buttons)
