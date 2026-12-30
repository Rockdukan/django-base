"""Настройки django-axes: защита входа от перебора паролей."""

# Сколько неудачных попыток разрешено до блокировки
AXES_FAILURE_LIMIT = 5

# На сколько блокировать (в часах): 0.5 = 30 минут
AXES_COOLOFF_TIME = 0.5

# Блокировать по паре «логин + IP», чтобы чужие попытки не закрыли вход владельцу
AXES_LOCKOUT_PARAMETERS = [["username", "ip_address"]]

# Обнулять счётчик неудач после успешного входа
AXES_RESET_ON_SUCCESS = True

# Записывать каждую неудачную попытку входа в отдельный журнал
AXES_ENABLE_ACCESS_FAILURE_LOG = True

# Сколько записей хранить на одного пользователя
AXES_ACCESS_FAILURE_LOG_PER_USER_LIMIT = 1000
