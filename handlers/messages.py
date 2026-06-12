"""
Обработчики обычных сообщений
"""
from aiogram import Router, F
from aiogram.types import Message
import logging
from utils.database import Database
from filters.message_filters import MessageDeleteFilter

logger = logging.getLogger(__name__)
router = Router()

# Инициализация БД будет выполнена при первом использовании
_db_instance = None

def get_db():
    """Получение экземпляра базы данных (singleton)"""
    global _db_instance
    if _db_instance is None:
        try:
            _db_instance = Database()
        except Exception as e:
            logger.error(f"Ошибка инициализации БД: {e}")
            return None
    return _db_instance

# Фильтр для удаления сообщений (можно настроить через переменные окружения)
DELETE_KEYWORDS = ["спам", "реклама", "ссылка"]  # Пример ключевых слов


@router.message(MessageDeleteFilter(keywords=DELETE_KEYWORDS))
async def delete_filtered_message(message: Message):
    """Удаление сообщений по фильтру"""
    try:
        await message.delete()
        logger.info(f"Сообщение удалено: user_id={message.from_user.id}, text={message.text[:50]}")
        db = get_db()
        if db:
            db.save_action(
                message.from_user.id,
                "message_deleted",
                f"Удалено сообщение: {message.text[:100] if message.text else 'без текста'}"
            )
    except Exception as e:
        logger.error(f"Ошибка при удалении сообщения: {e}")


@router.message(F.text)
async def handle_text_message(message: Message):
    """Обработчик текстовых сообщений"""
    text = message.text.lower()
    
    # Простая обработка запросов
    if any(word in text for word in ["отчет", "report"]):
        await message.answer(
            "📊 Для создания отчета используйте команду /report\n"
            "Опишите детали отчета, который вам нужен."
        )
        db = get_db()
        if db:
            db.save_action(message.from_user.id, "report_request", message.text[:200])
    
    elif any(word in text for word in ["исправ", "correction", "ошибка"]):
        await message.answer(
            "✏️ Для внесения исправления используйте команду /correction\n"
            "Опишите, что именно нужно исправить."
        )
        db = get_db()
        if db:
            db.save_action(message.from_user.id, "correction_request", message.text[:200])
    
    elif any(word in text for word in ["добав", "addition", "дополн"]):
        await message.answer(
            "➕ Для добавления дополнения используйте команду /addition\n"
            "Опишите, что нужно добавить."
        )
        db = get_db()
        if db:
            db.save_action(message.from_user.id, "addition_request", message.text[:200])
    
    else:
        await message.answer(
            "Я понимаю команды для работы с отчетами, исправлениями и дополнениями.\n"
            "Используйте /help для списка доступных команд."
        )
        db = get_db()
        if db:
            db.save_action(message.from_user.id, "general_message", message.text[:200])
    
    logger.info(f"Обработано сообщение от пользователя {message.from_user.id}")
