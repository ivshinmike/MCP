"""
Фильтры для удаления сообщений
"""
from aiogram import types
from aiogram.filters import BaseFilter
import logging

logger = logging.getLogger(__name__)


class MessageDeleteFilter(BaseFilter):
    """Фильтр для определения сообщений, которые нужно удалить"""
    
    def __init__(self, keywords: list = None, min_length: int = None, max_length: int = None):
        """
        Args:
            keywords: Список ключевых слов для удаления
            min_length: Минимальная длина сообщения для удаления
            max_length: Максимальная длина сообщения для удаления
        """
        self.keywords = keywords or []
        self.min_length = min_length
        self.max_length = max_length
    
    async def __call__(self, message: types.Message) -> bool:
        """Проверка сообщения на соответствие фильтру"""
        text = message.text or message.caption or ""
        
        # Проверка по ключевым словам
        if self.keywords:
            text_lower = text.lower()
            if any(keyword.lower() in text_lower for keyword in self.keywords):
                logger.info(f"Сообщение удалено по ключевому слову: {text[:50]}")
                return True
        
        # Проверка по длине
        if self.min_length is not None and len(text) < self.min_length:
            logger.info(f"Сообщение удалено: слишком короткое ({len(text)} символов)")
            return True
        
        if self.max_length is not None and len(text) > self.max_length:
            logger.info(f"Сообщение удалено: слишком длинное ({len(text)} символов)")
            return True
        
        return False
