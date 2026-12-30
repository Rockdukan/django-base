from .base import *


# -------------------------- DEBUG SETTINGS ----------------------------
DEBUG = True

# ------------------------ PROJECT DIRECTORIES -------------------------
STATICFILES_DIRS = [BASE_DIR / "static"]

# ------------------------- SECURITY SETTINGS --------------------------
SECRET_KEY = env.str("SECRET_KEY", default="dev-only-insecure-key")
# Локально работаем по HTTP, поэтому без редиректа и Secure-кук
SECURE_SSL_REDIRECT = False
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
# HSTS выключен
SECURE_HSTS_SECONDS = 0


# -------------------------- SESSION SETTINGS --------------------------
# Продлевать сессию при каждом запросе
SESSION_SAVE_EVERY_REQUEST = True

# -------------------------- EMAIL SETTINGS ----------------------------
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = env.str("DEFAULT_FROM_EMAIL", default="webmaster@localhost")
