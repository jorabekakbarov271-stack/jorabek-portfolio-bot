from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CallbackQueryHandler, ContextTypes

from bot.texts import PORTFOLIO_TEXT
from bot.keyboards import back_keyboard


async def portfolio_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        PORTFOLIO_TEXT,
        parse_mode=ParseMode.MARKDOWN_V2,
        reply_markup=back_keyboard(),
        disable_web_page_preview=True,
    )


def register_portfolio_handlers(app: Application) -> None:
    app.add_handler(CallbackQueryHandler(portfolio_callback, pattern="^portfolio$"))
