import logging

from telegram.ext import Application

from config import BOT_TOKEN
from bot.handlers import register_all_handlers

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN topilmadi! .env faylida BOT_TOKEN qiymatini kiriting "
            "(namuna uchun .env.example fayliga qarang)."
        )

    app = Application.builder().token(BOT_TOKEN).build()
    register_all_handlers(app)

    logger.info("Bot ishga tushdi...")
    app.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()
