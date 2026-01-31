import os
import sys
from dotenv import load_dotenv

load_dotenv()

print("=" * 50)
print("ФИНАЛЬНАЯ ПРОВЕРКА ПЕРЕД ЗАПУСКОМ")
print("=" * 50)

# Проверка Python
print(f"🐍 Python: {sys.version.split()[0]}")

# Проверка переменных .env
print("\n📄 Проверка .env файла:")
env_vars = {
    "BOT_TOKEN": os.getenv("BOT_TOKEN"),
    "SPREADSHEET_ID": os.getenv("SPREADSHEET_ID"),
    "ADMIN_IDS": os.getenv("ADMIN_IDS")
}

for key, value in env_vars.items():
    if value:
        print(f"  ✅ {key}: найдено ({len(value)} символов)")
    else:
        print(f"  ❌ {key}: НЕ НАЙДЕНО")

# Проверка модулей
print("\n📦 Проверка модулей:")
modules = ["telegram", "dotenv", "gspread", "oauth2client"]
for module in modules:
    try:
        __import__(module)
        print(f"  ✅ {module}")
    except ImportError:
        print(f"  ❌ {module}")

# Проверка структуры
print("\n📁 Проверка структуры:")
import os
paths = [
    ("config/settings.py", os.path.exists("config/settings.py")),
    ("bot/main.py", os.path.exists("bot/main.py")),
    ("bot/keyboards/main_menu.py", os.path.exists("bot/keyboards/main_menu.py")),
    ("data/service_account.json", os.path.exists("data/service_account.json"))
]

for path, exists in paths:
    print(f"  {'✅' if exists else '❌'} {path}")

print("\n" + "=" * 50)
# Итог
all_good = all(env_vars.values()) and all(os.path.exists(p[0]) for p in paths[:3])
if all_good:
    print("🎉 ВСЁ ГОТОВО! Запускайте бота:")
    print("   python bot/main.py")
else:
    print("⚠️  Есть проблемы. Исправьте вышеуказанные ошибки.")
print("=" * 50)