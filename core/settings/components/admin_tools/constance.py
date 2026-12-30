# Хранить значения в базе данных
CONSTANCE_BACKEND = "constance.backends.database.DatabaseBackend"

# Параметры в формате: имя: (значение по умолчанию, описание)
CONSTANCE_CONFIG = {
    "SITE_NAME": ("Example", "Название сайта"),
    "CONTACT_EMAIL": ("admin@example.com", "Email для обратной связи"),
}

# Группировка параметров на странице админки
CONSTANCE_CONFIG_FIELDSETS = {
    "Основные": ("SITE_NAME", "CONTACT_EMAIL"),
}
