#!/usr/bin/env python3
"""
Скрипт для тестирования API логистического сайта
"""

import requests
import json
import sys

BASE_URL = "http://localhost:8000/api"

def test_registration():
    """Тест регистрации пользователя"""
    print("=== Тест регистрации ===")
    
    data = {
        "username": "testuser",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User",
        "phone": "+1234567890",
        "role": "client",
        "password": "securepassword123",
        "password_confirm": "securepassword123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/register/", json=data)
    print(f"Статус: {response.status_code}")
    print(f"Текст ответа: {response.text}")
    try:
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print("Не удалось распарсить JSON ответ")
    
    if response.status_code == 201:
        return response.json().get('token')
    return None

def test_login():
    """Тест входа в систему"""
    print("\n=== Тест входа ===")
    
    data = {
        "username": "testuser",
        "password": "securepassword123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/login/", json=data)
    print(f"Статус: {response.status_code}")
    print(f"Текст ответа: {response.text}")
    try:
        print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print("Не удалось распарсить JSON ответ")
    
    if response.status_code == 200:
        return response.json().get('token')
    return None

def test_create_order(token):
    """Тест создания заказа"""
    print("\n=== Тест создания заказа ===")
    
    headers = {"Authorization": f"Token {token}"}
    data = {
        "sender_name": "Иван Иванов",
        "sender_phone": "+1234567890",
        "recipient_name": "Петр Петров",
        "recipient_phone": "+0987654321",
        "pickup_address": "Москва, ул. Ленина, 1",
        "delivery_address": "Санкт-Петербург, ул. Невский проспект, 10",
        "cargo_weight": "5.5",
        "cargo_description": "Документы"
    }
    
    response = requests.post(f"{BASE_URL}/orders/", json=data, headers=headers)
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    
    if response.status_code == 201:
        return response.json().get('id')
    return None

def test_get_orders(token):
    """Тест получения списка заказов"""
    print("\n=== Тест получения заказов ===")
    
    headers = {"Authorization": f"Token {token}"}
    response = requests.get(f"{BASE_URL}/orders/", headers=headers)
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_get_statistics(token):
    """Тест получения статистики"""
    print("\n=== Тест статистики ===")
    
    headers = {"Authorization": f"Token {token}"}
    response = requests.get(f"{BASE_URL}/orders/statistics/", headers=headers)
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def main():
    """Основная функция тестирования"""
    print("Запуск тестов API...")
    
    # Тест регистрации
    token = test_registration()
    if not token:
        print("Ошибка регистрации, попробуем войти...")
        token = test_login()
    
    if not token:
        print("Не удалось получить токен аутентификации")
        sys.exit(1)
    
    print(f"\nПолучен токен: {token}")
    
    # Тест создания заказа
    order_id = test_create_order(token)
    
    # Тест получения заказов
    test_get_orders(token)
    
    # Тест статистики
    test_get_statistics(token)
    
    print("\n=== Тесты завершены ===")

if __name__ == "__main__":
    main()
