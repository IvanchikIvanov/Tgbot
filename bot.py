import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from database import Database

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Инициализация базы данных
db = Database()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    db.add_user(user.id, user.username or user.first_name)
    await update.message.reply_text(
        f'Привет, {user.first_name}! Я бот с базой данных.\n'
        f'Используй /help для списка команд.'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help"""
    help_text = """
Доступные команды:
/start - Начать работу с ботом
/help - Показать это сообщение
/stats - Показать статистику
/data - Показать ваши данные
"""
    await update.message.reply_text(help_text)

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать статистику из БД"""
    user_id = update.effective_user.id
    stats_data = db.get_user_stats(user_id)
    await update.message.reply_text(
        f'Ваша статистика:\n'
        f'Сообщений отправлено: {stats_data["message_count"]}\n'
        f'Дата регистрации: {stats_data["registered_at"]}'
    )

async def get_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать данные пользователя"""
    user_id = update.effective_user.id
    user_data = db.get_user_data(user_id)
    if user_data:
        await update.message.reply_text(
            f'Ваши данные:\n'
            f'ID: {user_data["user_id"]}\n'
            f'Username: {user_data["username"]}\n'
            f'Зарегистрирован: {user_data["registered_at"]}'
        )
    else:
        await update.message.reply_text('Данные не найдены. Используйте /start.')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик текстовых сообщений"""
    user_id = update.effective_user.id
    message_text = update.message.text
    db.increment_message_count(user_id)
    await update.message.reply_text(f'Вы написали: {message_text}')

def main():
    """Главная функция запуска бота"""
    token = os.getenv('BOT_TOKEN')
    if not token:
        logger.error('BOT_TOKEN не установлен!')
        return
    
    # Инициализация БД
    db.init_db()
    
    # Создание приложения
    application = Application.builder().token(token).build()
    
    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("stats", stats))
    application.add_handler(CommandHandler("data", get_data))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запуск бота
    logger.info('Бот запущен')
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
