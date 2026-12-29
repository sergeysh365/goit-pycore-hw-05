from collections import Counter
import sys

def parse_log_line(line: str) -> dict: # функція для парсингу рядків логу.
    date, time, level, message = line.strip().split(" ", 3)
        
    parsed_line = {
        "date": date,
        "time": time,
        "level": level,
        "message": message,
    }
    return parsed_line
    
def load_logs(file_path: str) -> list: # функція для завантаження логів з файлу.
    logs = []
    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            for line in file:
                try:
                    logs.append(parse_log_line(line)) # Додаємо рядки в список
                except ValueError:
                    print(f"Попередження: файл містить некоректний рядок логу)")
    except FileNotFoundError:
        print(f"Помилка: файл за шляхом '{file_path}' не знайдено.")
    except (OSError, UnicodeDecodeError) as e:
        print(f"Помилка при читанні файлу: {e}")
    return logs

def filter_logs_by_level(logs: list, level: str) -> list: # функція для фільтрації логів за рівнем.
    return list(filter(lambda log: log["level"].upper() == level.upper(), logs))
  
def count_logs_by_level(logs: list) -> dict: # функція для підрахунку записів за рівнем логування.
    return dict(Counter(log["level"] for log in logs)) # # Витягуємо всі рівні зі списку словників і передаємо в Counter

def display_log_counts(counts: dict): # функція яка форматує та виводить результати.
    print(f"{'Рівень логування':<17} | {'Кількість':<10}") # Заголовок таблиці
    print("-" * 17 + "-|-" + "-" * 10) # Роздільник між заголовком і рядками таблиці
    
    for level, count in counts.items():
        print(f"{level:<17} | {count:<10}") # Формування рядків таблиці

if __name__ == "__main__":
    # Якщо не передали рівень (наприклад: py third_task.py log.txt)
    if len(sys.argv) >= 2:
        file_path = sys.argv[1]
        logs = load_logs(file_path)

        # Продовжуємо роботу лише якщо вдалося завантажити хоча б один лог
        if logs:
            all_logs = count_logs_by_level(logs)
            # Підраховуємо та виводимо статистику за всіма рівнями
            display_log_counts(all_logs)
        
            # Якщо додатково передали рівень (наприклад: py third_task.py log.txt info)
            if len(sys.argv) >= 3:
                level = sys.argv[2]
                print(f"\nДеталі логів для рівня '{level.upper()}':")
                filtered_logs = filter_logs_by_level(logs, level)
                if filtered_logs:
                    for log in filtered_logs: # Виведення відфільтрованих логів
                        print(f"{log['date']} {log['time']} {log['level']} {log['message']}")
                else:
                    print(f"Записів із рівнем '{level.upper()}' не знайдено.")

    else:
        print("Ви не вказали шлях до файлу.")

