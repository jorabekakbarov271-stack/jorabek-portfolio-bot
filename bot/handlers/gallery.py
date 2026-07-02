import os

from telegram import Update, InputMediaPhoto
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import GALLERY_TEXT, GALLERY_EMPTY_TEXT
from bot.keyboards import back_keyboard
from config import GALLERY_DIR

ALLOWED_EXT = (".jpg", ".jpeg", ".png")


async def gallery_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    files = []
    if os.path.isdir(GALLERY_DIR):
        files = sorted(f for f in os.listdir(GALLERY_DIR) if f.lower().endswith(ALLOWED_EXT))

    if not files:
        await query.edit_message_text(
            GALLERY_TEXT + "\n\n" + GALLERY_EMPTY_TEXT,
            parse_mode=ParseMode.MARKDOWN_V2,
            reply_markup=back_keyboard(),
        )
        return

    await query.edit_message_text(
        GALLERY_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=back_keyboard(),
    )

    media_group = [
        InputMediaPhoto(open(os.path.join(GALLERY_DIR, f), "rb")) for f in files[:10]
    ]
    await context.bot.send_media_group(chat_id=query.message.chat_id, media=media_group)


def register_gallery_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(gallery_callback, pattern="^gallery$"))
