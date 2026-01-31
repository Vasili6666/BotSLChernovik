from telegram import ReplyKeyboardMarkup, KeyboardButton

def get_main_menu() -> ReplyKeyboardMarkup:
    """Главное меню с 3 кнопками на польском"""
    keyboard = [
        [KeyboardButton("📋 Instrukcja oficjalna"), KeyboardButton("🗺️ Baza wiedzy kierowców")],
        [KeyboardButton("📢 Powiadomienia")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)


def get_back_button() -> ReplyKeyboardMarkup:
    """Кнопка возврата в главное меню"""
    keyboard = [[KeyboardButton("🔙 Wróć do menu głównego")]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)