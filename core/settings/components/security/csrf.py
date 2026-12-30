"""
Настройки защиты от CSRF-атак в Django

Компонент отвечает за:
1. Конфигурацию CSRF-защиты
2. Настройки CSRF-токенов и их срока действия
3. Настройки доверенных источников
4. Параметры CSRF-cookie
"""

import environ

env = environ.Env()


# ------------------ ОСНОВНЫЕ НАСТРОЙКИ CSRF -------------------

# Возраст CSRF-cookie в секундах (по умолчанию 1 год)
CSRF_COOKIE_AGE = 60 * 60 * 24 * 365

# Домен для CSRF-cookie
CSRF_COOKIE_DOMAIN = env("CSRF_COOKIE_DOMAIN", default=None)

# Путь для CSRF-cookie
CSRF_COOKIE_PATH = "/"

# Имя CSRF-cookie
CSRF_COOKIE_NAME = "csrftoken"

# Имя заголовка для CSRF-токена
CSRF_HEADER_NAME = "HTTP_X_CSRFTOKEN"

# Установить флаг HttpOnly для CSRF-cookie
CSRF_COOKIE_HTTPONLY = False

# Установить флаг Secure для CSRF-cookie
CSRF_COOKIE_SECURE = env.bool("CSRF_COOKIE_SECURE", default=True)

# SameSite флаг для CSRF-cookie
CSRF_COOKIE_SAMESITE = "Lax"


# ------------------ ДОВЕРЕННЫЕ ИСТОЧНИКИ -------------------

# Список доверенных источников для CSRF
CSRF_TRUSTED_ORIGINS = env.list(
    "CSRF_TRUSTED_ORIGINS",
    default=[
        "http://127.0.0.1:8050",
        "http://localhost:8050",
    ],
)

# ------------------ ДОПОЛНИТЕЛЬНЫЕ НАСТРОЙКИ -------------------

# Использовать CSRF с куки сессий
CSRF_USE_SESSIONS = False

# Сбрасывать CSRF-токен при выходе пользователя
CSRF_ROTATE_ON_LOGOUT = False



# ------------------ ОБРАБОТКА ОШИБОК CSRF -------------------

# View для обработки ошибок CSRF
CSRF_FAILURE_VIEW = "django.views.csrf.csrf_failure"
