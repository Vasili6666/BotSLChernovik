import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Токен бота
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    
    # ID администратора (используем ADMIN_IDS из .env)
    ADMIN_IDS = os.getenv("ADMIN_IDS", "").split(",")  # Список ID
    ADMIN_ID = int(ADMIN_IDS[0]) if ADMIN_IDS and ADMIN_IDS[0].strip() else 0
    
    # Google Sheets настройки
    GOOGLE_SHEETS_CREDENTIALS = "data/service_account.json"
    SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
    
    # Проверка обязательных переменных
    @classmethod
    def validate(cls):
        if not cls.BOT_TOKEN:
            raise ValueError("❌ BOT_TOKEN не установлен в .env файле")
        if not cls.SPREADSHEET_ID:
            raise ValueError("❌ SPREADSHEET_ID не установлен в .env файле")
        return True