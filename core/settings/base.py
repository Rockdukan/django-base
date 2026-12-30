from pathlib import Path

import environ
from split_settings.tools import include


# ------------------------ PROJECT DIRECTORIES -------------------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent
LOGS_DIR = BASE_DIR / "logs"
LOGS_DIR.mkdir(exist_ok=True)



# ------------------------------ ENVIRON -------------------------------
env = environ.Env()
environ.Env.read_env(BASE_DIR / ".env")

# -------------------------- DEBUG SETTINGS ----------------------------
DEBUG = env.bool("DEBUG", default=False)

# ------------------------- SECURITY SETTINGS --------------------------
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["127.0.0.1", "localhost"])

# --------------------------- SITE SETTINGS ----------------------------
SITE_ID = 1

# ------------------------- SERVER SETTINGS ----------------------------
WSGI_APPLICATION = "core.wsgi.application"
ASGI_APPLICATION = "core.asgi.application"

# -------------------------- URL SETTINGS ------------------------------
ROOT_URLCONF = "core.urls"

# ---------------------------- STATICFILES -----------------------------
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
STATIC_URL = "/static/"
# Механизмы для поиска статических файлов
STATICFILES_FINDERS = (
    # Поиск в директориях, указанных в STATICFILES_DIRS
    "django.contrib.staticfiles.finders.FileSystemFinder",
    # Поиск в поддиректории static каждого приложения
    "django.contrib.staticfiles.finders.AppDirectoriesFinder",
)

# --------------------------- AUTH SETTINGS ----------------------------
AUTHENTICATION_BACKENDS = [
    "axes.backends.AxesStandaloneBackend",
    "django.contrib.auth.backends.ModelBackend",
]

# -------------------------- MODELS SETTINGS ---------------------------
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ------------------------ MIDDLEWARE SETTINGS -------------------------
MIDDLEWARE = [
    "core.middlewares.healthcheck.HealthcheckMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "core.middlewares.request_id.RequestIdMiddleware",
    "core.middlewares.request_log_middleware.RequestLogMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "auditlog.middleware.AuditlogMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "core.middlewares.admin_language.AdminLanguageMiddleware",
    "core.middlewares.permissions_policy.PermissionsPolicyMiddleware",
    "django.contrib.redirects.middleware.RedirectFallbackMiddleware",
    "axes.middleware.AxesMiddleware",
]

# ------------------------- TEMPLATE SETTINGS --------------------------
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                # ------------------ DJANGO -------------------
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.request",
                "django.template.context_processors.debug",
                # ------------------ OTHER --------------------
                "core.context_processors.current_date_info",
            ],
        },
    },
]

# -------------------------- INSTALLED APPS ----------------------------
INSTALLED_APPS = [
    # ------------------ ADMIN --------------------
    "lucus",

    # ------------------ DJANGO -------------------
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.messages",
    "django.contrib.redirects",
    "django.contrib.sessions",
    "django.contrib.sites",
    "django.contrib.sitemaps",
    "django.contrib.staticfiles",

    # ------------------ OTHER --------------------
    "auditlog",
    "axes",
    "constance",
    "constance.backends.database",
    "log_viewer",
    "solo",

    # ----------------- PROJECT -------------------
    "apps.index",
]

# ------------------------ ADDITIONAL SETTINGS -------------------------
include(
    "components/database/sqlite.py",
    "components/security/base.py",
    # "components/security/content_security.py",
    # "components/security/cors.py",
    "components/security/csrf.py",
    # "components/security/orm_security.py",
    "components/security/session.py",
    "components/security/axes.py",
    "components/caches.py",
    # "components/compression.py",
    "components/internationalization/base.py",
    # "components/internationalization/modeltranslation.py",
    "components/logging.py",
    "components/admin_tools/auditlog.py",
    "components/admin_tools/log_viewer.py",
    "components/admin_tools/constance.py",
    "components/lucus.py",
)
