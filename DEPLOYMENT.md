# Инструкции по развертыванию

## Настройка базы данных MySQL

1. Установите MySQL Server
2. Создайте базу данных:
   ```sql
   CREATE DATABASE logistics_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

## Настройка переменных окружения

1. Скопируйте `env_template.txt` в `.env`
2. Заполните настройки в `.env`:
   ```
   DB_PASSWORD=your_mysql_password
   SECRET_KEY=your-secret-key-here
   ```

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Применение миграций

```bash
python manage.py makemigrations
python manage.py migrate
```

## Создание суперпользователя

```bash
python manage.py createsuperuser
```

## Запуск сервера

```bash
python manage.py runserver
```

## Для продакшена

1. Установите `DEBUG=False` в `.env`
2. Добавьте домен в `ALLOWED_HOSTS`
3. Настройте статические файлы
4. Используйте WSGI сервер (например, Gunicorn)
