"""
Обработчики команд бота
"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
import logging
from utils.database import Database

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


@router.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    await message.answer(
        "👋 Добро пожаловать в бота налогового консультанта для ИП!\n\n"
        "Я помогу вам с:\n"
        "• Отчетами\n"
        "• Исправлениями\n"
        "• Дополнениями\n\n"
        "Используйте /help для списка команд"
    )
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "start", "Пользователь запустил бота")
    logger.info(f"Пользователь {message.from_user.id} запустил бота")


@router.message(Command("help"))
async def cmd_help(message: Message):
    """Обработчик команды /help"""
    help_text = (
        "📋 Доступные команды:\n\n"
        "/start - Начать работу с ботом\n"
        "/help - Показать эту справку\n"
        "/report - Создать отчет\n"
        "/correction - Внести исправление\n"
        "/addition - Добавить дополнение\n"
        "/history - Показать историю действий\n"
        "/delete_filter - Настроить фильтр удаления сообщений"
    )
    await message.answer(help_text)
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "help", "Просмотр справки")


@router.message(Command("report"))
async def cmd_report(message: Message):
    """Обработчик команды /report"""
    await message.answer(
        "📊 Создание отчета\n\n"
        "Пожалуйста, опишите отчет, который нужно создать.\n"
        "Например: 'Отчет за январь 2024'"
    )
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "report", "Запрос на создание отчета")
    logger.info(f"Пользователь {message.from_user.id} запросил создание отчета")


@router.message(Command("correction"))
async def cmd_correction(message: Message):
    """Обработчик команды /correction"""
    await message.answer(
        "✏️ Внесение исправления\n\n"
        "Опишите, что нужно исправить.\n"
        "Например: 'Исправить сумму в декларации за 2023 год'"
    )
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "correction", "Запрос на исправление")
    logger.info(f"Пользователь {message.from_user.id} запросил исправление")


@router.message(Command("addition"))
async def cmd_addition(message: Message):
    """Обработчик команды /addition"""
    await message.answer(
        "➕ Добавление дополнения\n\n"
        "Опишите, что нужно добавить.\n"
        "Например: 'Добавить расходы на рекламу в отчет'"
    )
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "addition", "Запрос на дополнение")
    logger.info(f"Пользователь {message.from_user.id} запросил дополнение")


@router.message(Command("history"))
async def cmd_history(message: Message):
    """Обработчик команды /history - показать историю действий"""
    db = get_db()
    if not db:
        await message.answer("❌ Ошибка подключения к базе данных")
        return
    
    actions = db.get_user_actions(message.from_user.id, limit=10)
    
    if not actions:
        await message.answer("📜 История действий пуста")
        return
    
    history_text = "📜 История ваших действий:\n\n"
    for i, action in enumerate(actions, 1):
        action_type = action['action_type']
        description = action['action_description'] or "Без описания"
        timestamp = action['timestamp'].strftime("%d.%m.%Y %H:%M")
        history_text += f"{i}. {action_type}\n"
        history_text += f"   {description}\n"
        history_text += f"   {timestamp}\n\n"
    
    await message.answer(history_text)
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "history", "Просмотр истории действий")


@router.message(Command("delete_filter"))
async def cmd_delete_filter(message: Message):
    """Обработчик команды /delete_filter"""
    await message.answer(
        "🗑️ Настройка фильтра удаления сообщений\n\n"
        "Фильтр удаления сообщений настраивается администратором.\n"
        "По умолчанию удаляются сообщения с запрещенными словами."
    )
    db = get_db()
    if db:
        db.save_action(message.from_user.id, "delete_filter", "Настройка фильтра удаления")
