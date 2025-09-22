# API Документация - Логистический сайт

## Базовый URL
```
http://localhost:8000/api/
```

## Аутентификация

API использует токен-аутентификацию. После успешной регистрации или входа в систему вы получите токен, который необходимо передавать в заголовке `Authorization: Token <your_token>` для всех защищенных эндпоинтов.

## Эндпоинты

### Аутентификация (`/api/auth/`)

#### 1. Регистрация пользователя
- **URL:** `POST /api/auth/register/`
- **Права доступа:** Публичный
- **Описание:** Создание нового пользователя

**Тело запроса:**
```json
{
    "username": "string",
    "email": "string",
    "first_name": "string",
    "last_name": "string",
    "phone": "string",
    "role": "client|admin",
    "password": "string",
    "password_confirm": "string"
}
```

**Ответ:**
```json
{
    "message": "Пользователь успешно зарегистрирован",
    "token": "string",
    "user": {
        "id": 1,
        "username": "string",
        "email": "string",
        "first_name": "string",
        "last_name": "string",
        "phone": "string",
        "role": "client",
        "role_display": "Клиент",
        "date_joined": "2024-01-01T00:00:00Z"
    }
}
```

#### 2. Вход в систему
- **URL:** `POST /api/auth/login/`
- **Права доступа:** Публичный
- **Описание:** Аутентификация пользователя

**Тело запроса:**
```json
{
    "username": "string",
    "password": "string"
}
```

**Ответ:**
```json
{
    "message": "Успешный вход в систему",
    "token": "string",
    "user": {
        "id": 1,
        "username": "string",
        "email": "string",
        "first_name": "string",
        "last_name": "string",
        "phone": "string",
        "role": "client",
        "role_display": "Клиент",
        "date_joined": "2024-01-01T00:00:00Z"
    }
}
```

#### 3. Выход из системы
- **URL:** `POST /api/auth/logout/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Выход из системы и удаление токена

**Ответ:**
```json
{
    "message": "Успешный выход из системы"
}
```

#### 4. Получение профиля
- **URL:** `GET /api/auth/profile/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Получение информации о текущем пользователе

**Ответ:**
```json
{
    "id": 1,
    "username": "string",
    "email": "string",
    "first_name": "string",
    "last_name": "string",
    "phone": "string",
    "role": "client",
    "role_display": "Клиент",
    "date_joined": "2024-01-01T00:00:00Z"
}
```

#### 5. Обновление профиля
- **URL:** `PATCH /api/auth/profile/update/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Обновление информации о пользователе

**Тело запроса:**
```json
{
    "email": "string",
    "first_name": "string",
    "last_name": "string",
    "phone": "string"
}
```

#### 6. Смена пароля
- **URL:** `POST /api/auth/change-password/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Смена пароля пользователя

**Тело запроса:**
```json
{
    "old_password": "string",
    "new_password": "string",
    "new_password_confirm": "string"
}
```

### Заказы (`/api/orders/`)

#### 1. Список заказов
- **URL:** `GET /api/orders/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Получение списка заказов (клиенты видят только свои заказы, администраторы - все)

**Параметры запроса:**
- `status` - фильтр по статусу (accepted, processing, in_transit, delivered)
- `search` - поиск по имени отправителя, получателя, адресам
- `ordering` - сортировка (created_at, updated_at, cargo_weight)
- `page` - номер страницы для пагинации

**Ответ:**
```json
{
    "count": 10,
    "next": "http://localhost:8000/api/orders/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "sender_name": "string",
            "recipient_name": "string",
            "pickup_address": "string",
            "delivery_address": "string",
            "cargo_weight": "10.50",
            "status": "accepted",
            "status_display": "Принята",
            "status_display_class": "primary",
            "created_at": "2024-01-01T00:00:00Z",
            "updated_at": "2024-01-01T00:00:00Z"
        }
    ]
}
```

#### 2. Создание заказа
- **URL:** `POST /api/orders/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Создание нового заказа

**Тело запроса:**
```json
{
    "sender_name": "string",
    "sender_phone": "string",
    "recipient_name": "string",
    "recipient_phone": "string",
    "pickup_address": "string",
    "delivery_address": "string",
    "cargo_weight": "10.50",
    "cargo_description": "string"
}
```

**Ответ:**
```json
{
    "id": 1,
    "sender_name": "string",
    "sender_phone": "string",
    "recipient_name": "string",
    "recipient_phone": "string",
    "pickup_address": "string",
    "delivery_address": "string",
    "cargo_weight": "10.50",
    "cargo_description": "string",
    "status": "accepted",
    "status_display": "Принята",
    "status_display_class": "primary",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z",
    "client": 1,
    "client_info": {
        "id": 1,
        "username": "string",
        "email": "string",
        "first_name": "string",
        "last_name": "string",
        "phone": "string",
        "role": "client",
        "role_display": "Клиент",
        "date_joined": "2024-01-01T00:00:00Z"
    }
}
```

#### 3. Детали заказа
- **URL:** `GET /api/orders/{id}/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Получение детальной информации о заказе

#### 4. Обновление заказа
- **URL:** `PATCH /api/orders/{id}/`
- **Права доступа:** Аутентифицированный пользователь (только статус для админов)
- **Описание:** Обновление заказа

**Тело запроса (только для администраторов):**
```json
{
    "status": "processing"
}
```

#### 5. Удаление заказа
- **URL:** `DELETE /api/orders/{id}/`
- **Права доступа:** Администратор
- **Описание:** Удаление заказа

#### 6. Мои заказы
- **URL:** `GET /api/orders/my/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Получение заказов текущего пользователя

#### 7. Статистика заказов
- **URL:** `GET /api/orders/statistics/`
- **Права доступа:** Аутентифицированный пользователь
- **Описание:** Получение статистики по заказам

**Ответ:**
```json
{
    "total_orders": 10,
    "orders_by_status": {
        "Принята": 3,
        "В обработке": 2,
        "В пути": 4,
        "Доставлена": 1
    }
}
```

#### 8. Обновление статуса заказа
- **URL:** `PATCH /api/orders/{id}/update-status/`
- **Права доступа:** Администратор
- **Описание:** Обновление статуса заказа

**Тело запроса:**
```json
{
    "status": "in_transit"
}
```

#### 9. Административный список заказов
- **URL:** `GET /api/orders/admin/all/`
- **Права доступа:** Администратор
- **Описание:** Полный список всех заказов с расширенной информацией

## Коды статусов заказов

- `accepted` - Принята
- `processing` - В обработке
- `in_transit` - В пути
- `delivered` - Доставлена

## Роли пользователей

- `client` - Клиент (может создавать и просматривать свои заказы)
- `admin` - Администратор (может управлять всеми заказами)

## Коды ошибок

- `400` - Неверный запрос
- `401` - Не авторизован
- `403` - Доступ запрещен
- `404` - Не найдено
- `500` - Внутренняя ошибка сервера

## Примеры использования

### Регистрация и создание заказа

```bash
# 1. Регистрация
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "first_name": "Test",
    "last_name": "User",
    "phone": "+1234567890",
    "role": "client",
    "password": "securepassword123",
    "password_confirm": "securepassword123"
  }'

# 2. Создание заказа (используйте токен из ответа регистрации)
curl -X POST http://localhost:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token your_token_here" \
  -d '{
    "sender_name": "Иван Иванов",
    "sender_phone": "+1234567890",
    "recipient_name": "Петр Петров",
    "recipient_phone": "+0987654321",
    "pickup_address": "Москва, ул. Ленина, 1",
    "delivery_address": "Санкт-Петербург, ул. Невский проспект, 10",
    "cargo_weight": "5.5",
    "cargo_description": "Документы"
  }'
```

### Получение списка заказов с фильтрацией

```bash
# Получить заказы со статусом "accepted"
curl -X GET "http://localhost:8000/api/orders/?status=accepted" \
  -H "Authorization: Token your_token_here"

# Поиск по адресу
curl -X GET "http://localhost:8000/api/orders/?search=Москва" \
  -H "Authorization: Token your_token_here"

# Сортировка по дате создания
curl -X GET "http://localhost:8000/api/orders/?ordering=-created_at" \
  -H "Authorization: Token your_token_here"
```
