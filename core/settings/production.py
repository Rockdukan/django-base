from .base import *


# -------------------------- DEBUG SETTINGS ----------------------------
DEBUG = False

# ------------------------ PROJECT DIRECTORIES -------------------------
STATIC_ROOT = BASE_DIR / "static"


# ------------------------- SECURITY SETTINGS --------------------------
SECRET_KEY = env.str("SECRET_KEY")
# Перенаправление с HTTP на HTTPS
SECURE_SSL_REDIRECT = True
# Куки CSRF и сессии передаются только по HTTPS
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True

# -------------------------- SESSION SETTINGS --------------------------
# Продлевать сессию при каждом запросе
SESSION_SAVE_EVERY_REQUEST = True


# -------------------------- EMAIL SETTINGS ----------------------------
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = env.str("EMAIL_HOST", default="localhost")
EMAIL_PORT = env.int("EMAIL_PORT", default=25)
EMAIL_HOST_USER = env.str("EMAIL_HOST_USER", default="")
EMAIL_HOST_PASSWORD = env.str("EMAIL_HOST_PASSWORD", default="")
EMAIL_USE_TLS = env.bool("EMAIL_USE_TLS", default=False)
EMAIL_USE_SSL = env.bool("EMAIL_USE_SSL", default=False)
DEFAULT_FROM_EMAIL = env.str("DEFAULT_FROM_EMAIL", default="webmaster@localhost")
