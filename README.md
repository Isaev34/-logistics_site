# Логистическая система

Django-приложение для управления заявками на доставку грузов с использованием PostgreSQL.

## Функционал

### Для клиентов:
- Регистрация и авторизация
- Создание заявок на доставку
- Просмотр списка своих заявок
- Отслеживание статуса заявок
- Редактирование профиля

### Для администраторов:
- Просмотр всех заявок в системе
- Поиск и фильтрация заявок
- Изменение статуса заявок
- Детальная информация о заявках и клиентах

## Установка и запуск

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Настройка PostgreSQL

Создайте базу данных PostgreSQL:

```sql
CREATE DATABASE logistics_db;
CREATE USER postgres WITH PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE logistics_db TO postgres;
```

### 3. Настройка Django

Скопируйте настройки базы данных в `logistics_site/settings.py` (уже настроено):

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "logistics_db",
        "USER": "postgres",
        "PASSWORD": "postgres",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### 4. Выполнение миграций

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Создание суперпользователя

```bash
python manage.py createsuperuser
```

### 6. Запуск сервера

```bash
python manage.py runserver
```

Приложение будет доступно по адресу: http://127.0.0.1:8000/

## Структура проекта

```
logistics_site/
├── accounts/                 # Приложение для пользователей
│   ├── models.py            # Модель пользователя
│   ├── forms.py             # Формы регистрации
│   ├── views.py             # Представления
│   └── urls.py              # URL маршруты
├── orders/                   # Приложение для заявок
│   ├── models.py            # Модель заявки
│   ├── forms.py             # Формы заявок
│   ├── views.py             # Представления
│   └── urls.py              # URL маршруты
├── templates/                # HTML шаблоны
│   ├── base.html            # Базовый шаблон
│   ├── accounts/            # Шаблоны пользователей
│   └── orders/              # Шаблоны заявок
└── logistics_site/          # Настройки проекта
    ├── settings.py          # Конфигурация
    └── urls.py              # Главные URL
```

## Модели данных

### User (Пользователь)
- username - имя пользователя
- email - электронная почта
- first_name, last_name - имя и фамилия
- phone - телефон
- role - роль (client/admin)

### Order (Заявка)
- sender_name, sender_phone - отправитель
- recipient_name, recipient_phone - получатель
- pickup_address, delivery_address - адреса
- cargo_weight, cargo_description - информация о грузе
- status - статус заявки
- created_at, updated_at - даты
- client - связь с пользователем

## Статусы заявок

- **Принята** - заявка создана и принята в обработку
- **В обработке** - заявка обрабатывается логистом
- **В пути** - груз в процессе доставки
- **Доставлена** - заявка успешно завершена

## Технологии

- Django 4.2.7
- PostgreSQL
- Bootstrap 5.3
- Python 3.8+

## Автор

Создано для курса по Django и веб-разработке.



