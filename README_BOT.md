# Telegram Бот - Налоговый Консультант для ИП

Telegram-бот для налогового консультанта начального уровня для индивидуальных предпринимателей.

## Возможности

- ✅ Удаление сообщений по фильтру (ключевые слова, длина)
- ✅ Логирование всех действий в файл `bot.log`
- ✅ Подключение к удаленной базе данных PostgreSQL
- ✅ Сохранение истории действий в БД (отчеты, исправления, дополнения)
- ✅ Модульная структура кода

## Структура проекта

```
.
├── bot/
│   ├── __init__.py
│   └── bot.py              # Основной файл запуска бота
├── handlers/
│   ├── __init__.py
│   ├── commands.py         # Обработчики команд (/start, /help, /report и т.д.)
│   └── messages.py         # Обработчики обычных сообщений
├── filters/
│   ├── __init__.py
│   └── message_filters.py  # Фильтры для удаления сообщений
├── utils/
│   ├── __init__.py
│   ├── database.py         # Работа с PostgreSQL
│   └── logger.py           # Настройка логирования
├── Dockerfile.bot          # Dockerfile для бота
├── docker-compose.yml      # Конфигурация всех сервисов
├── requirements.txt        # Зависимости Python
└── .env.example            # Пример переменных окружения
```

## Установка и запуск

### 1. Получение токена бота

1. Найдите [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте команду `/newbot`
3. Следуйте инструкциям и получите токен бота

### 2. Настройка переменных окружения

Скопируйте `.env.example` в `.env` и заполните:

```bash
cp .env.example .env
```

Отредактируйте `.env`:
- `BOT_TOKEN` - токен вашего бота от BotFather
- `DB_PASSWORD` - пароль для PostgreSQL (если отличается)

### 3. Запуск через Docker Compose

```bash
docker-compose up --build
```

Это запустит:
- PostgreSQL базу данных
- API сервис (FastAPI)
- Telegram бота
- Frontend (nginx)

### 4. Остановка

```bash
docker-compose down
```

## Команды бота

- `/start` - Начать работу с ботом
- `/help` - Показать справку
- `/report` - Создать отчет
- `/correction` - Внести исправление
- `/addition` - Добавить дополнение
- `/history` - Показать историю действий
- `/delete_filter` - Настройка фильтра удаления сообщений

## База данных

Бот автоматически создает таблицу `bot_actions` при первом запуске:

```sql
CREATE TABLE bot_actions (
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL,
    action_type VARCHAR(100) NOT NULL,
    action_description TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Логирование

Все действия бота логируются в файл `bot.log` с ротацией (максимум 10MB, 5 файлов).

## Фильтры удаления сообщений

По умолчанию удаляются сообщения, содержащие ключевые слова: "спам", "реклама", "ссылка".

Настройка фильтров в `handlers/messages.py`:

```python
DELETE_KEYWORDS = ["спам", "реклама", "ссылка"]
```

## Разработка

### Локальный запуск (без Docker)

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Создайте `.env` файл с переменными окружения

3. Запустите бота:
```bash
python -m bot.bot
```

## Структура базы данных

### Таблица bot_actions

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| user_id | BIGINT | ID пользователя Telegram |
| action_type | VARCHAR(100) | Тип действия (report, correction, addition и т.д.) |
| action_description | TEXT | Описание действия |
| timestamp | TIMESTAMP | Время действия |

## Лицензия

MIT
