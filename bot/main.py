import sys
import os

# Добавляем корень проекта в Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Теперь импортируем
from config.settings import Config
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext
import logging

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler('logs/bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: CallbackContext) -> None:
    """Обработчик команды /start"""
    user = update.effective_user
    welcome_text = (
        f"👋 Witaj, {user.first_name}!\n\n"
        f"🤖 Jestem Twoim asystentem - SL Express Driver Assistant\n\n"
        f"📋 **Instrukcja oficjalna** - oficjalne przepisy firmy\n"
        f"🗺️ **Baza wiedzy kierowców** - przydatne miejsca od kolegów\n"
        f"📢 **Powiadomienia** - ustawienia i aktualizacje\n\n"
        f"Wybierz sekcję:"
    )
    
    from bot.keyboards.main_menu import get_main_menu
    await update.message.reply_text(welcome_text, reply_markup=get_main_menu())


async def help_command(update: Update, context: CallbackContext) -> None:
    """Обработчик команды /help"""
    help_text = (
        "🆘 **Pomoc**\n\n"
        "📌 Dostępne komendy:\n"
        "• /start - pokaż menu główne\n"
        "• /help - pomoc\n\n"
        "📌 Dostępne opcje:\n"
        "• 📋 Instrukcja oficjalna\n"
        "• 🗺️ Baza wiedzy kierowców\n"
        "• 📢 Powiadomienia\n\n"
        "Problemy? Skontaktuj się z administratorem."
    )
    
    from bot.keyboards.main_menu import get_main_menu
    await update.message.reply_text(help_text, reply_markup=get_main_menu())


async def handle_main_menu(update: Update, context: CallbackContext) -> None:
    """Обработчик кнопок главного меню"""
    text = update.message.text
    
    if text == "📋 Instrukcja oficjalna":
        await update.message.reply_text("📋 Ładuję instrukcje oficjalne...")
    elif text == "🗺️ Baza wiedzy kierowców":
        await update.message.reply_text("🗺️ Ładuję bazę wiedzy...")
    elif text == "📢 Powiadomienia":
        await update.message.reply_text("📢 Ustawienia powiadomień...")
    elif text == "🔙 Wróć do menu głównego":
        from bot.keyboards.main_menu import get_main_menu
        await update.message.reply_text("Wracam do menu głównego:", reply_markup=get_main_menu())


async def error_handler(update: Update, context: CallbackContext) -> None:
    """Обработчик ошибок"""
    logger.error(f"Błąd: {context.error}")


def main() -> None:
    """Запуск бота"""
    try:
        # Проверяем настройки
        Config.validate()
        logger.info("✅ Конфигурация проверена")
    except ValueError as e:
        logger.error(str(e))
        return
    
    # Создаем Application
    application = Application.builder().token(Config.BOT_TOKEN).build()
    
    # Регистрируем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_main_menu))
    application.add_error_handler(error_handler)
    
    # Запускаем
    logger.info("🚀 Uruchamiam bota SL Express Assistant...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    import os
    os.makedirs('logs', exist_ok=True)
    main()