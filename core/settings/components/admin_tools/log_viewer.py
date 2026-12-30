# Каталог с логами (LOGS_DIR задан в base.py)
LOG_VIEWER_FILES_DIR = str(LOGS_DIR)

# Маска имён файлов, включая ротированные (general.log.1)
LOG_VIEWER_FILES_PATTERN = "*.log*"

# Сколько записей показывать на странице
LOG_VIEWER_PAGE_LENGTH = 25

# Сколько строк файла читать за один раз
LOG_VIEWER_MAX_READ_LINES = 1000

# Сколько файлов показывать на странице списка
LOG_VIEWER_FILE_LIST_MAX_ITEMS_PER_PAGE = 25

# Метки, по которым определяется начало записи в логе
LOG_VIEWER_PATTERNS = ["[INFO]", "[DEBUG]", "[WARNING]", "[ERROR]", "[CRITICAL]"]
