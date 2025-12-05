# Telegram Bot с базой данных

Telegram бот с интеграцией SQLite базы данных, готовый к деплою через GitHub Actions.

## Возможности

- Команды: `/start`, `/help`, `/stats`, `/data`
- Хранение данных пользователей в SQLite
- Подсчет сообщений
- Готов к деплою на различные платформы

## Установка и запуск локально

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Создайте файл `.env` или установите переменную окружения:
```bash
export BOT_TOKEN=your_bot_token_here
```

3. Запустите бота:
```bash
python bot.py
```

## Деплой

### Вариант 1: Railway (рекомендуется)

1. Зарегистрируйтесь на [Railway](https://railway.app)
2. Создайте новый проект из GitHub репозитория
3. Добавьте переменную окружения `BOT_TOKEN` в настройках проекта
4. Railway автоматически определит Dockerfile и задеплоит бота

### Вариант 2: Render

1. Зарегистрируйтесь на [Render](https://render.com)
2. Создайте новый Web Service из GitHub репозитория
3. Настройки:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python bot.py`
4. Добавьте переменную окружения `BOT_TOKEN`
5. Deploy

### Вариант 3: Fly.io

1. Установите Fly CLI: `curl -L https://fly.io/install.sh | sh`
2. Авторизуйтесь: `fly auth login`
3. Создайте приложение: `fly launch`
4. Установите секрет: `fly secrets set BOT_TOKEN=your_token`
5. Деплой: `fly deploy`

### Вариант 4: VPS с Docker

1. Склонируйте репозиторий на сервер
2. Соберите образ: `docker build -t telegram-bot .`
3. Запустите контейнер:
```bash
docker run -d \
  --name telegram-bot \
  -e BOT_TOKEN=your_bot_token \
  -v $(pwd)/bot.db:/app/bot.db \
  telegram-bot
```

## Переменные окружения

- `BOT_TOKEN` - токен бота от @BotFather (обязательно)

## Структура проекта

```
.
├── bot.py              # Основной файл бота
├── database.py         # Работа с БД
├── requirements.txt    # Зависимости Python
├── Dockerfile          # Docker образ
└── .github/workflows/  # GitHub Actions
```

## Получение токена бота

1. Откройте [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте `/newbot`
3. Следуйте инструкциям
4. Скопируйте полученный токен

## База данных

Используется SQLite для простоты. Файл `bot.db` создается автоматически при первом запуске.

Для продакшена рекомендуется использовать PostgreSQL или другую БД. Для этого измените `database.py`.
