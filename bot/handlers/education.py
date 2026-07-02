from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import EDUCATION_TEXT
from bot.keyboards import back_keyboard


async def education_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        EDUCATION_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=back_keyboard(),
        disable_web_page_preview=True,
    )


def register_education_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(education_callback, pattern="^education$"))
