import os

from telegram import Update, InputMediaPhoto
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import CERTIFICATES_TEXT, CERTIFICATES_EMPTY_TEXT
from bot.keyboards import back_keyboard
from config import CERTIFICATES_DIR

ALLOWED_EXT = (".jpg", ".jpeg", ".png")


async def certificates_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    files = []
    if os.path.isdir(CERTIFICATES_DIR):
        files = sorted(
            f for f in os.listdir(CERTIFICATES_DIR) if f.lower().endswith(ALLOWED_EXT)
        )

    if not files:
        # Sertifikatlar hali yuklanmagan - matnli xabar
        await query.edit_message_text(
            CERTIFICATES_TEXT + "\n\n" + CERTIFICATES_EMPTY_TEXT,
            parse_mode=ParseMode.MARKDOWN_V2,
            reply_markup=back_keyboard(),
        )
        return

    # Avval eski xabarni matn bilan yangilaymiz, keyin rasmlarni alohida yuboramiz
    await query.edit_message_text(
        CERTIFICATES_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=back_keyboard(),
    )

    media_group = [
        InputMediaPhoto(open(os.path.join(CERTIFICATES_DIR, f), "rb")) for f in files[:10]
    ]
    await context.bot.send_media_group(chat_id=query.message.chat_id, media=media_group)


def register_certificates_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(certificates_callback, pattern="^certificates$"))
