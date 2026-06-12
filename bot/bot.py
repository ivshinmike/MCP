"""
Основной файл для запуска Telegram бота
"""
import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from handlers import commands, messages
from utils.logger import setup_logger
from utils.database import Database

# Загрузка переменных окружения из .env файла
load_dotenv()

# Настройка логирования
logger = setup_logger()

# Получение токена из переменных окружения
BOT_TOKEN = os.getenv('BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в переменных окружения!")

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# Регистрация роутеров
dp.include_router(commands.router)
dp.include_router(messages.router)


async def main():
    """Основная функция запуска бота"""
    logger.info("Запуск бота...")
    
    # Проверка подключения к БД
    try:
        logger.info("Проверка подключения к базе данных...")
        db = Database()
        logger.info("Подключение к базе данных успешно")
        db.close()
    except Exception as e:
        logger.error(f"Ошибка подключения к базе данных: {e}")
        logger.warning("Бот будет работать без сохранения в БД")
    
    # Запуск polling
    logger.info("Начало polling...")
    logger.info(f"Токен бота: {'установлен' if BOT_TOKEN else 'НЕ УСТАНОВЛЕН'}")
    try:
        await dp.start_polling(bot, skip_updates=True)
    except Exception as e:
        logger.error(f"Ошибка при запуске бота: {e}", exc_info=True)
        raise
    finally:
        logger.info("Закрытие сессии бота...")
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
