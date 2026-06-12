"""
Модуль для работы с базой данных PostgreSQL
"""
import psycopg2
from psycopg2 import sql
from psycopg2.extras import RealDictCursor
import logging
from typing import Optional, List, Dict
import os

logger = logging.getLogger(__name__)


class Database:
    """Класс для работы с базой данных"""
    
    def __init__(self):
        self.conn = None
        self._connect()
        self._create_tables()
    
    def _connect(self):
        """Подключение к базе данных"""
        try:
            self.conn = psycopg2.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                port=int(os.getenv('DB_PORT', 5432)),
                database=os.getenv('DB_NAME', 'db_test'),
                user=os.getenv('DB_USER', 'postgres'),
                password=os.getenv('DB_PASSWORD', 'tn4S023O!')
            )
            logger.info("Успешное подключение к базе данных")
        except psycopg2.Error as e:
            logger.error(f"Ошибка подключения к базе данных: {e}")
            raise
    
    def _create_tables(self):
        """Создание таблиц, если они не существуют"""
        try:
            with self.conn.cursor() as cur:
                # Таблица для истории действий бота
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS bot_actions (
                        id SERIAL PRIMARY KEY,
                        user_id BIGINT NOT NULL,
                        action_type VARCHAR(100) NOT NULL,
                        action_description TEXT,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                """)
                
                # Индекс для быстрого поиска по user_id
                cur.execute("""
                    CREATE INDEX IF NOT EXISTS idx_bot_actions_user_id 
                    ON bot_actions(user_id);
                """)
                
                # Индекс для поиска по timestamp
                cur.execute("""
                    CREATE INDEX IF NOT EXISTS idx_bot_actions_timestamp 
                    ON bot_actions(timestamp);
                """)
                
                self.conn.commit()
                logger.info("Таблицы успешно созданы или уже существуют")
        except psycopg2.Error as e:
            logger.error(f"Ошибка при создании таблиц: {e}")
            self.conn.rollback()
            raise
    
    def save_action(self, user_id: int, action_type: str, action_description: str = None):
        """
        Сохранение действия пользователя в базу данных
        
        Args:
            user_id: ID пользователя Telegram
            action_type: Тип действия (например, 'report', 'correction', 'addition')
            action_description: Описание действия
        """
        try:
            with self.conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO bot_actions (user_id, action_type, action_description)
                    VALUES (%s, %s, %s)
                """, (user_id, action_type, action_description))
                self.conn.commit()
                logger.info(f"Действие сохранено: user_id={user_id}, type={action_type}")
        except psycopg2.Error as e:
            logger.error(f"Ошибка при сохранении действия: {e}")
            self.conn.rollback()
    
    def get_user_actions(self, user_id: int, limit: int = 10) -> List[Dict]:
        """
        Получение истории действий пользователя
        
        Args:
            user_id: ID пользователя Telegram
            limit: Максимальное количество записей
        
        Returns:
            Список словарей с действиями
        """
        try:
            with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute("""
                    SELECT action_type, action_description, timestamp
                    FROM bot_actions
                    WHERE user_id = %s
                    ORDER BY timestamp DESC
                    LIMIT %s
                """, (user_id, limit))
                return cur.fetchall()
        except psycopg2.Error as e:
            logger.error(f"Ошибка при получении действий: {e}")
            return []
    
    def close(self):
        """Закрытие соединения с базой данных"""
        if self.conn:
            self.conn.close()
            logger.info("Соединение с базой данных закрыто")
