import os

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import CV_CAPTION, CV_NOT_FOUND_TEXT
from bot.keyboards import back_keyboard
from config import CV_FILE_PATH


async def cv_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if not os.path.isfile(CV_FILE_PATH):
        await query.edit_message_text(
            CV_NOT_FOUND_TEXT,
            parse_mode=ParseMode.MARKDOWN_V2,
            reply_markup=back_keyboard(),
        )
        return

    with open(CV_FILE_PATH, "rb") as cv_file:
        await context.bot.send_document(
            chat_id=query.message.chat_id,
            document=cv_file,
            caption=CV_CAPTION,
            parse_mode=ParseMode.MARKDOWN_V2,
            reply_markup=back_keyboard(),
        )


def register_cv_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(cv_callback, pattern="^cv$"))
