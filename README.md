# Telegram Course Bot - Production Ready

Telegram bot для продажи курсов с автоматической выдачей доступа к закрытому каналу на 30 дней.

## ⚙️ Возможности

- ✅ Покупка курсов через бота
- ✅ Автоматическая генерация одноразовых invite-ссылок
- ✅ Автоматическое удаление пользователей через 30 дней
- ✅ Админ-панель для управления заявками
- ✅ Добавление новых курсов через команду `/addcourse`
- ✅ Health check endpoint для мониторинга
- ✅ SQLite база данных
- ✅ Полное логирование

## 📋 Требования

- Python 3.11+
- Telegram Bot Token
- Канал в Telegram (бот должен быть админом)

## 🚀 Быстрый старт (локально)

### 1. Клонируйте репозиторий
```bash
git clone <your-repo>
cd telegram-course-bot
```

### 2. Создайте виртуальное окружение
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

### 3. Установите зависимости
```bash
pip install -r requirements.txt
```

### 4. Настройте переменные окружения

Скопируйте `.env.example` в `.env`:
```bash
cp .env.example .env
```

Отредактируйте `.env`:
```env
BOT_TOKEN=8444733065:AAGYZ1lcJH7xofN9PGWQsk4bgtfTYPbgJFY
ADMIN_ID=930701700
CHANNEL_CHAT_ID=-1002345678901
CHANNEL_INVITE_LINK=https://t.me/+43j3vHFauXhlY2Ji
HEALTH_CHECK_PORT=8080
```

**Важно!** Получите `CHANNEL_CHAT_ID`:
1. Добавьте бота в канал
2. Отправьте сообщение в канал
3. Перейдите: `https://api.telegram.org/bot<BOT_TOKEN>/getUpdates`
4. Найдите `"chat":{"id":-100XXXXXXXXX}`

### 5. Запустите бота
```bash
python bot.py
```

## 🐳 Запуск в Docker

### 1. Создайте `.env` файл (см. выше)

### 2. Скопируйте docker-compose
```bash
cp docker-compose.example.yml docker-compose.yml
```

### 3. Запустите
```bash
docker-compose up -d
```

### 4. Просмотр логов
```bash
docker-compose logs -f
```

### 5. Остановка
```bash
docker-compose down
```

## ☁️ Деплой на Render.com

### Шаг 1: Подготовка

1. Создайте аккаунт на [render.com](https://render.com)
2. Загрузите код в GitHub репозиторий

### Шаг 2: Создание Web Service

1. Dashboard → New → Web Service
2. Подключите ваш GitHub репозиторий
3. Настройки:
   - **Name**: `telegram-course-bot`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
   - **Plan**: Free (или выше)

### Шаг 3: Добавление переменных окружения

В разделе "Environment":
```
BOT_TOKEN = 8444733065:AAGYZ1lcJH7xofN9PGWQsk4bgtfTYPbgJFY
ADMIN_ID = 930701700
CHANNEL_CHAT_ID = -1002345678901
CHANNEL_INVITE_LINK = https://t.me/+43j3vHFauXhlY2Ji
HEALTH_CHECK_PORT = 8080
```

### Шаг 4: Deploy

Нажмите "Create Web Service" - бот автоматически задеплоится!

### Шаг 5: Проверка

Откройте: `https://your-service.onrender.com/health` - должно вернуть "OK"

## 🖥️ Деплой на VPS (Ubuntu)

### Шаг 1: Подключение к серверу
```bash
ssh root@your-server-ip
```

### Шаг 2: Установка зависимостей
```bash
apt update
apt install -y python3.11 python3.11-venv python3-pip git
```

### Шаг 3: Клонирование проекта
```bash
cd /opt
git clone <your-repo> telegram-bot
cd telegram-bot
```

### Шаг 4: Настройка окружения
```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Шаг 5: Создание .env
```bash
nano .env
```

Вставьте переменные (см. выше), сохраните (Ctrl+X, Y, Enter)

### Шаг 6: Создание systemd service
```bash
nano /etc/systemd/system/telegram-bot.service
```

Содержимое:
```ini
[Unit]
Description=Telegram Course Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/telegram-bot
Environment="PATH=/opt/telegram-bot/venv/bin"
ExecStart=/opt/telegram-bot/venv/bin/python /opt/telegram-bot/bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Шаг 7: Запуск
```bash
systemctl daemon-reload
systemctl enable telegram-bot
systemctl start telegram-bot
```

### Шаг 8: Проверка статуса
```bash
systemctl status telegram-bot
```

### Просмотр логов
```bash
journalctl -u telegram-bot -f
# или
tail -f /opt/telegram-bot/bot.log
```

### Команды управления
```bash
systemctl stop telegram-bot      # Остановить
systemctl restart telegram-bot   # Перезапустить
systemctl status telegram-bot    # Статус
```

## 🔧 Настройка Telegram

### Критически важно!

1. **Сделайте бота админом канала**:
   - Откройте канал
   - Настройки → Администраторы → Добавить администратора
   - Выберите вашего бота
   - Дайте права: "Invite Users via Link"

2. **Получите CHANNEL_CHAT_ID**:
```bash
   # Отправьте сообщение в канал, затем:
   curl https://api.telegram.org/bot<BOT_TOKEN>/getUpdates
   # Найдите "chat":{"id":-100XXXXXXXXX}
```

3. **Проверьте права бота**:
   - Бот должен видеть канал
   - Бот должен создавать invite ссылки
   - Если нет прав - бот отправит сообщение "свяжитесь с админом"

## 📱 Использование

### Для пользователей

1. Нажать `/start`
2. Выбрать "📘 Kurslarni sotib olish"
3. Выбрать курс
4. Оплатить по реквизитам
5. Отправить скриншот оплаты
6. Дождаться подтверждения от админа
7. Получить ссылку на канал (действует 30 дней)

### Для админа

1. Получить уведомление о новой оплате
2. Нажать "✅ Tasdiqlash" или "❌ Rad etish"
3. При подтверждении - пользователь автоматически получит ссылку
4. Добавлять курсы командой `/addcourse`

## 🔄 Автоматическое удаление через 30 дней

Бот автоматически проверяет истёкшие подписки каждый час:

- Удаляет пользователя из канала (ban + unban)
- Отправляет уведомление пользователю
- Обновляет статус заказа на "expired"

**Важно**: Планировщик запускается автоматически при старте бота. Никаких дополнительных настроек не требуется!

## 📊 Структура базы данных

### Таблица `courses`

| Поле | Тип | Описание |
|------|-----|----------|
| id | INTEGER | ID курса |
| name | TEXT | Название |
| description | TEXT | Описание |
| price | REAL | Цена |
| channel_link | TEXT | Ссылка на канал |
| created_at | TIMESTAMP | Дата создания |

### Таблица `orders`

| Поле | Тип | Описание |
|------|-----|----------|
| id | INTEGER | ID заказа |
| user_id | INTEGER | Telegram ID |
| username | TEXT | Username |
| first_name | TEXT | Имя |
| course_id | INTEGER | ID курса |
| screenshot_file_id | TEXT | File ID скриншота |
| status | TEXT | pending/approved/rejected/expired/pending_error |
| invite_link | TEXT | Ссылка-приглашение |
| created_at | TIMESTAMP | Дата создания |
| expire_at | TIMESTAMP | Дата истечения |

## 🐛 Отладка

### Проблема: Бот не создаёт invite ссылки

**Решение**:
1. Проверьте, что бот админ канала
2. Проверьте права бота (Invite Users via Link)
3. Проверьте `CHANNEL_CHAT_ID` в `.env`
4. Смотрите логи: `tail -f bot.log`

### Проблема: Бот не удаляет пользователей через 30 дней

**Решение**:
1. Убедитесь, что бот запущен (планировщик работает автоматически)
2. Проверьте права бота в канале
3. Смотрите логи на ошибки

### Проблема: База данных не создаётся

**Решение**:
1. Проверьте права на запись в папку `data/`
2. Создайте вручную: `mkdir -p data`
3. Права: `chmod 755 data/`

### Просмотр логов
```bash
# Локально
tail -f bot.log

# Docker
docker-compose logs -f

# VPS (systemd)
journalctl -u telegram-bot -f

# VPS (файл)
tail -f /opt/telegram-bot/bot.log
```

## ✅ Чек-лист перед запуском

- [ ] Создан Telegram бот через @BotFather
- [ ] Создан приватный канал
- [ ] Бот добавлен в канал как админ
- [ ] Бот имеет право "Invite Users via Link"
- [ ] Получен `CHANNEL_CHAT_ID` (через getUpdates)
- [ ] Заполнен `.env` файл
- [ ] Установлены зависимости
- [ ] База данных инициализирована
- [ ] Бот запущен и отвечает на `/start`
- [ ] Health check работает (для Render/Railway)

## 📞 Поддержка

Если возникли проблемы:

1. Проверьте логи (`bot.log` или `journalctl`)
2. Убедитесь, что все переменные в `.env` правильные
3. Проверьте права бота в канале
4. Проверьте подключение к интернету

## 📄 Лицензия

MIT License

---

**Важно**: Храните `.env` файл в секрете! Не загружайте его в публичные репозитории!