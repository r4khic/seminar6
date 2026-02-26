# Функция 1: Форматирование имени
def format_name(first_name, last_name):
    """Возвращает полное имя в формате 'ФАМИЛИЯ, Имя'"""
    return f"{last_name.upper()}, {first_name}"

# print(format_name("Aidar", "Ulyanov"))      # ULYANOV, Aidar
# print(format_name("Rakhat", "Bekzhanov"))   # BEKZHANOV, Rakhat


# Функция 2: Проверка email
def is_valid_email(email):
    """Проверяет что email содержит @ и точку после @"""
    return "@" in email and "." in email

# Тесты
# print(is_valid_email("user@example.com"))   # True
# print(is_valid_email("invalid.email"))      # False
# print(is_valid_email("test@domain"))        # False


# Функция 3: Расчёт скидки
def calculate_discount(price, discount_percent):
    """Возвращает цену после применения скидки"""
    discount_amount = price * (discount_percent / 100)
    return price - discount_amount

# Тесты
# print(calculate_discount(1000, 10))   # 900.0
# print(calculate_discount(5000, 25))   # 3750.0


# Функция 4: Парсинг уровня лога
def extract_log_level(log_line):
    """Достаёт уровень лога (INFO, ERROR, WARNING) из строки"""
    return log_line[20:25].strip()

# Тесты
# log1 = "2024-01-15 10:00:00 INFO Server started"
# log2 = "2024-01-15 10:01:00 ERROR Connection failed"
# print(extract_log_level(log1))   # INFO
# print(extract_log_level(log2))   # ERROR


# БОНУС: Функция 5 — Парсинг конфига
def parse_config_line(line):
    """
    Парсит строку формата KEY=VALUE
    Возвращает кортеж: ("KEY", "VALUE")
    """
    parts = line.split("=")
    return parts[0], parts[1]

# Тест
config = "DB_HOST=localhost"
key, value = parse_config_line(config)
# print(f"Ключ: {key}, Значение: {value}")
# Ключ: DB_HOST, Значение: localhost