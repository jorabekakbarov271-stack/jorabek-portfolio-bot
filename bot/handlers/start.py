from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

from bot.texts import WELCOME_TEXT
from bot.keyboards import main_menu_keyboard


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """/start buyrug'i - bosh sahifani ko'rsatadi."""
    await update.message.reply_text(
        WELCOME_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True,
    )


async def home_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """'Bosh menyu' tugmasi bosilganda - bosh sahifaga qaytaradi."""
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        WELCOME_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=main_menu_keyboard(),
        disable_web_page_preview=True,
    )


def register_start_handlers(app: Application) -> None:
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(home_callback, pattern="^home$"))
