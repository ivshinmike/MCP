# Быстрый старт Telegram бота

## Шаги для запуска

### 1. Получите токен бота
- Откройте [@BotFather](https://t.me/BotFather) в Telegram
- Отправьте `/newbot` и следуйте инструкциям
- Скопируйте полученный токен

### 2. Настройте переменные окружения
```bash
# Скопируйте пример
cp .env.example .env

# Отредактируйте .env и добавьте токен:
BOT_TOKEN=ваш_токен_от_BotFather
```

### 3. Запустите все сервисы
```bash
docker-compose up --build
```

### 4. Проверьте работу бота
- Найдите вашего бота в Telegram
- Отправьте команду `/start`
- Проверьте логи: `docker-compose logs bot`

## Остановка
```bash
docker-compose down
```

## Просмотр логов
```bash
# Все сервисы
docker-compose logs -f

# Только бот
docker-compose logs -f bot

# Только база данных
docker-compose logs -f postgres
```
