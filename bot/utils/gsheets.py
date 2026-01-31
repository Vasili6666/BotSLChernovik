"""
Модуль для работы с Google Sheets.
Отвечает за чтение и запись данных в таблицы.
"""

import gspread
from typing import List, Dict, Optional, Any
from datetime import datetime
from config.settings import Config
import logging

# Настройка логирования
logger = logging.getLogger(__name__)

class GoogleSheetsManager:
    """
    Менеджер для работы с Google Sheets.
    
    Основные функции:
    1. Подключение к Google Sheets
    2. Чтение данных из таблиц
    3. Запись данных в таблицы
    """
    
    def __init__(self):
        """Инициализация подключения к Google Sheets."""
        self._connect_to_google_sheets()
    
    def _connect_to_google_sheets(self):
        """Устанавливает соединение с Google Sheets."""
        try:
            logger.info("🔗 Подключаемся к Google Sheets...")
            
            # Авторизация через Service Account
            self.gc = gspread.service_account(filename=Config.SERVICE_ACCOUNT_FILE)
            
            # Открываем таблицу по ID
            self.spreadsheet = self.gc.open_by_key(Config.SPREADSHEET_ID)
            
            logger.info(f"✅ Google Sheets подключен: {self.spreadsheet.title}")
            
        except FileNotFoundError as e:
            logger.error("❌ Файл service_account.json не найден!")
            logger.error("Положите его в папку data/")
            raise
        except Exception as e:
            logger.error(f"❌ Ошибка подключения к Google Sheets: {e}")
            raise
    
    def test_connection(self) -> bool:
        """
        Тестирует подключение к таблице.
        
        Returns:
            bool: True если подключение успешно
        """
        try:
            sheets = self.spreadsheet.worksheets()
            logger.info(f"📊 Найдено листов: {len(sheets)}")
            for sheet in sheets:
                logger.info(f"  - {sheet.title}")
            return True
        except Exception as e:
            logger.error(f"❌ Тест подключения провален: {e}")
            return False
    
    # ========== МЕТОДЫ ДЛЯ ИНСТРУКЦИИ ==========
    
    def get_instruction_sections(self) -> List[Dict]:
        """
        Получает все разделы инструкции.
        
        Returns:
            List[Dict]: Список разделов инструкции
        """
        try:
            sheet = self.spreadsheet.worksheet(Config.SHEETS['instruction_sections'])
            records = sheet.get_all_records()
            logger.info(f"📖 Загружено разделов инструкции: {len(records)}")
            return records
        except Exception as e:
            logger.error(f"❌ Ошибка получения разделов инструкции: {e}")
            return []
    
    def get_instruction_section_by_id(self, section_id: int) -> Optional[Dict]:
        """
        Получает конкретный раздел инструкции по ID.
        
        Args:
            section_id (int): ID раздела (1-18)
            
        Returns:
            Optional[Dict]: Данные раздела или None если не найден
        """
        try:
            sections = self.get_instruction_sections()
            for section in sections:
                if section.get('section_id') == section_id:
                    return section
            logger.warning(f"Раздел инструкции {section_id} не найден")
            return None
        except Exception as e:
            logger.error(f"❌ Ошибка получения раздела {section_id}: {e}")
            return None
    
    # ========== МЕТОДЫ ДЛЯ БАЗЫ ЗНАНИЙ ==========
    
    def get_kb_categories(self) -> List[Dict]:
        """
        Получает все категории базы знаний.
        
        Returns:
            List[Dict]: Список категорий
        """
        try:
            sheet = self.spreadsheet.worksheet(Config.SHEETS['kb_categories'])
            records = sheet.get_all_records()
            logger.info(f"🗺️ Загружено категорий базы знаний: {len(records)}")
            return records
        except Exception as e:
            logger.error(f"❌ Ошибка получения категорий: {e}")
            return []
    
    def get_kb_category_by_id(self, category_id: int) -> Optional[Dict]:
        """
        Получает категорию базы знаний по ID.
        
        Args:
            category_id (int): ID категории (1-6)
            
        Returns:
            Optional[Dict]: Данные категории или None
        """
        try:
            categories = self.get_kb_categories()
            for category in categories:
                if category.get('cat_id') == category_id:
                    return category
            logger.warning(f"Категория {category_id} не найдена")
            return None
        except Exception as e:
            logger.error(f"❌ Ошибка получения категории {category_id}: {e}")
            return None
    
    # ========== МЕТОДЫ ДЛЯ ПОЛЬЗОВАТЕЛЕЙ ==========
    
    def get_user_by_id(self, user_id: int) -> Optional[Dict]:
        """
        Получает данные пользователя по ID.
        
        Args:
            user_id (int): ID пользователя в Telegram
            
        Returns:
            Optional[Dict]: Данные пользователя или None
        """
        try:
            sheet = self.spreadsheet.worksheet(Config.SHEETS['users'])
            records = sheet.get_all_records()
            
            for user in records:
                if user.get('user_id') == user_id:
                    return user
            
            # Если пользователь не найден, создаем нового
            return self._create_new_user(user_id)
            
        except Exception as e:
            logger.error(f"❌ Ошибка получения пользователя {user_id}: {e}")
            return None
    
    def _create_new_user(self, user_id: int) -> Dict:
        """
        Создает новую запись пользователя.
        
        Args:
            user_id (int): ID пользователя в Telegram
            
        Returns:
            Dict: Данные нового пользователя
        """
        # Пока возвращаем заглушку
        return {
            'user_id': user_id,
            'language': 'pl',
            'notifications': True,
            'created_at': datetime.now().strftime('%Y-%m-%d')
        }
    
    # ========== УТИЛИТЫ ==========
    
    def get_all_sheets_info(self) -> List[str]:
        """
        Получает информацию о всех листах в таблице.
        
        Returns:
            List[str]: Список названий листов
        """
        try:
            sheets = self.spreadsheet.worksheets()
            return [sheet.title for sheet in sheets]
        except Exception as e:
            logger.error(f"❌ Ошибка получения информации о листах: {e}")
            return []

# Создаем глобальный экземпляр менеджера
gs_manager = GoogleSheetsManager()