# run_bot.py - главный файл для запуска бота
import os
import sys

# Устанавливаем текущую директорию как корень проекта
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

print("=" * 60)
print("🚀 SL EXPRESS DRIVER ASSISTANT BOT")
print("=" * 60)

# Проверяем все импорты
print("\n📦 Проверка импортов...")

try:
    # 1. Проверяем config
    from config.settings import Config
    print("✅ config.settings - OK")
    
    # 2. Проверяем .env
    Config.validate()
    print("✅ .env файл - OK")
    
    # 3. Проверяем telegram
    from telegram import __version__ as tg_version
    print(f"✅ python-telegram-bot v{tg_version} - OK")
    
    # 4. Проверяем keyboards
    from bot.keyboards.main_menu import get_main_menu
    print("✅ keyboards - OK")
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("\nПроверьте наличие файлов:")
    import os
    print(f"config/__init__.py: {'✅' if os.path.exists('config/__init__.py') else '❌'}")
    print(f"config/settings.py: {'✅' if os.path.exists('config/settings.py') else '❌'}")
    print(f"bot/__init__.py: {'✅' if os.path.exists('bot/__init__.py') else '❌'}")
    input("\nНажмите Enter для выхода...")
    sys.exit(1)
except ValueError as e:
    print(f"❌ Ошибка конфигурации: {e}")
    input("\nНажмите Enter для выхода...")
    sys.exit(1)

# Если все проверки прошли, запускаем бота
print("\n" + "=" * 60)
print("✅ ВСЁ ГОТОВО! Запускаю бота...")
print("=" * 60)

try:
    from bot.main import main
    main()
except KeyboardInterrupt:
    print("\n\n🛑 Бот остановлен пользователем")
except Exception as e:
    print(f"\n❌ Критическая ошибка: {e}")
    import traceback
    traceback.print_exc()
    input("\nНажмите Enter для выхода...")