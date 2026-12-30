import environ

env = environ.Env()

DATABASES = {
    "default": env.db(
        "DATABASE_URL",
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
    )
}

# Проверять соединение перед повторным использованием
DATABASES["default"]["CONN_HEALTH_CHECKS"] = True

# Роутеры для перенаправления запросов между
# несколькими БД, если необходимо
DATABASE_ROUTERS = []

# Кастомные пути для модулей миграций
MIGRATION_MODULES = {}
