# Отслеживать все модели проекта
AUDITLOG_INCLUDE_ALL_MODELS = True

# Поля, которые не пишутся в аудит (хеши паролей)
AUDITLOG_EXCLUDE_TRACKING_FIELDS = ("password",)

# Модели, которые не отслеживаются (сессии и попытки входа)
AUDITLOG_EXCLUDE_TRACKING_MODELS = (
    "sessions.session",
    "axes.accessattempt",
    "axes.accesslog",
    "axes.accessfailurelog",
)
