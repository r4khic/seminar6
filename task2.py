# log_parser.py

log_line = "2024-01-15 10:23:45 ERROR [database] Connection timeout after 30s"

date = log_line[0:10]
print(f"Дата: {date}")

time = log_line[11:19]
print(f"Время: {time}")

level = log_line[20:25]
print(f"Уровень: {level}")

is_error = "ERROR" in log_line
print(f"Это ошибка? {is_error}")

fixed_log = log_line.replace("ERROR", "WARNING")
print(fixed_log)

lowercase_log = log_line.lower()
print(lowercase_log)

messy_log = "   " + log_line + "   "
clean_log = messy_log.strip()
print(clean_log)

bracket_pos = log_line.find("]")
message = log_line[bracket_pos + 1:]
print(f"Сообщение: {message}")