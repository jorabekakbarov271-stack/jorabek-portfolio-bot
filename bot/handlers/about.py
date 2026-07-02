from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import ABOUT_TEXT
from bot.keyboards import back_keyboard


async def about_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        ABOUT_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=back_keyboard(),
        disable_web_page_preview=True,
    )


def register_about_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(about_callback, pattern="^about$"))
