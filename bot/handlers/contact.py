from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import CONTACT_TEXT
from bot.keyboards import contact_keyboard


async def contact_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        CONTACT_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=contact_keyboard(),
        disable_web_page_preview=True,
    )


def register_contact_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(contact_callback, pattern="^contact$"))
