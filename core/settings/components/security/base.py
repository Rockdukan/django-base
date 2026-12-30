"""
Настройки безопасности Django

Компонент отвечает за:
1. Настройки защиты от XSS, CSRF и других атак
2. Конфигурацию HTTPS и SSL
3. Настройки паролей и их хэширования
4. Настройки доступа к сайту
"""

import environ

env = environ.Env()

# ----------------- НАСТРОЙКИ ЗАЩИТЫ HTTP-ЗАГОЛОВКОВ -------------------

# HSTS: сколько секунд браузер ходит на сайт только по HTTPS.

# Увеличивайте (например, до 31536000), когда HTTPS на домене проверен
SECURE_HSTS_SECONDS = env.int("SECURE_HSTS_SECONDS", default=3600)

# Распространить HSTS на все поддомены
SECURE_HSTS_INCLUDE_SUBDOMAINS = False

# Разрешить внесение домена в preload-список браузеров
SECURE_HSTS_PRELOAD = False

# Защита от атак на основе Content-Type
SECURE_CONTENT_TYPE_NOSNIFF = True



# Указывает, как определить, что запрос пришел
# через HTTPS, при работе за прокси
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Что передавать в заголовке Referer при переходе на другие сайты
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"


# ------------------- НАСТРОЙКИ ХЭШИРОВАНИЯ ПАРОЛЕЙ --------------------

# Алгоритмы хэширования паролей (в порядке приоритета)
PASSWORD_HASHERS = [
    # PBKDF2 с SHA-256 - надежный алгоритм, доступный по умолчанию
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    # PBKDF2 с SHA-1 - для совместимости
    "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
    # Argon2 - рекомендуемый алгоритм (требует argon2-cffi)
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    # BCrypt - еще один хороший алгоритм (требует bcrypt)
    "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
]


# ------------------------- ВАЛИДАЦИЯ ПАРОЛЕЙ --------------------------

# Минимальная длина пароля
MIN_PASSWORD_LENGTH = 8

# Валидаторы пароля проверяют его надежность
AUTH_PASSWORD_VALIDATORS = [
    # Проверка схожести с данными пользователя
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    # Проверка минимальной длины
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": MIN_PASSWORD_LENGTH},
    },
    # Проверка на распространенные пароли
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    # Проверка на числовой пароль
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
