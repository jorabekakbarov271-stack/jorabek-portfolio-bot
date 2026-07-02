from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import SOCIAL_TEXT
from bot.keyboards import social_keyboard


async def social_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        SOCIAL_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=social_keyboard(),
        disable_web_page_preview=True,
    )


def register_social_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(social_callback, pattern="^social$"))
