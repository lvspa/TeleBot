import logging
from telegram import Chat, ChatMember, ChatMemberUpdated, Update, ForceReply
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    ChatMemberHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters, CallbackContext,
)


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

async def start(update:Update, context: CallbackContext) -> None:
    user=update.effective_user
    user_id=user.id
    await update.message.reply_html(
        rf'ID:{user_id}----Olá {user.mention_html()},tudo bem ? Começa hoje o Super Feirão Automotivo TurboCar 2025!',
        reply_markup=ForceReply(selective=True),)





#sync def info(update:Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    #await update.message.reply_text('Teste de função start em /info')


















def main() -> None:

    application = Application.builder().token("8336107181:AAGRhBlI9vJDenuCKhcB4f0KcPuS7wlDCgY").build()

    application.add_handler(CommandHandler( 'start',start))

    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":

    main()

