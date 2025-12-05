import sqlite3
import os
import logging
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, db_path='bot.db'):
        self.db_path = db_path
    
    @contextmanager
    def get_connection(self):
        """Контекстный менеджер для работы с БД"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def init_db(self):
        """Инициализация таблиц БД"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Таблица пользователей
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    registered_at TEXT NOT NULL,
                    message_count INTEGER DEFAULT 0
                )
            ''')
            logger.info('База данных инициализирована')
    
    def add_user(self, user_id: int, username: str):
        """Добавить пользователя в БД"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR IGNORE INTO users (user_id, username, registered_at, message_count)
                VALUES (?, ?, ?, 0)
            ''', (user_id, username, datetime.now().isoformat()))
    
    def get_user_data(self, user_id: int):
        """Получить данные пользователя"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def get_user_stats(self, user_id: int):
        """Получить статистику пользователя"""
        user_data = self.get_user_data(user_id)
        if user_data:
            return {
                'message_count': user_data.get('message_count', 0),
                'registered_at': user_data.get('registered_at', 'N/A')
            }
        return {'message_count': 0, 'registered_at': 'N/A'}
    
    def increment_message_count(self, user_id: int):
        """Увеличить счетчик сообщений"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE users 
                SET message_count = message_count + 1 
                WHERE user_id = ?
            ''', (user_id,))
            # Если пользователя нет, создаем его
            if cursor.rowcount == 0:
                self.add_user(user_id, f'user_{user_id}')
