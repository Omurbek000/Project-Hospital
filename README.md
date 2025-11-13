# 🏥 Hospital Management System API

Django REST API для системы управления больницей с полнофункциональным интерфейсом тестирования.

## 🚀 Возможности

- **Управление отделениями** больницы
- **Онлайн запись на прием** к врачам
- **Система отзывов** пациентов
- **JWT аутентификация** с поддержкой социальных провайдеров
- **Административная панель** для управления данными
- **API тестер** для интерактивного тестирования endpoints

## 🛠 Технологии

- **Backend**: Django 4.2 + Django REST Framework
- **Аутентификация**: Django Allauth + JWT
- **База данных**: PostgreSQL / SQLite
- **Frontend**: HTML/CSS/JS (API тестер)
- **Деплой**: AWS Elastic Beanstalk

## 📦 Установка

```bash
# Клонирование репозитория
git clone https://github.com/ваш-username/hospital-api.git
cd hospital-api

# Создание виртуального окружения
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows

# Установка зависимостей
pip install -r requirements.txt

# Настройка базы данных
python manage.py migrate
python manage.py createsuperuser

# Запуск сервера
python manage.py runserver