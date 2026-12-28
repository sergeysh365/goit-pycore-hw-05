from pathlib import Path
from collections import Counter
import sys
#from rich import print # бібліотека rich підміняє вбудовану функцію print в пайтоні
from rich.table import Table


def parse_log_line(line: str) -> dict: # функція для парсингу рядків логу.
    date, time, level, *message = line.strip().split(" ", 3)
        
    parsed_line = {
        "date": date,
        "time": time,
        "level": level,
        "message": message,
    }
    return parsed_line
    
def load_logs(file_path: str) -> list: # функція для завантаження логів з файлу.
    logs = []
    with open(file_path, mode="r", encoding="utf-8") as file:
        for line in file:
            if line.strip():  # ігноруємо порожні рядки, якщо вони є
                logs.append(parse_log_line(line))
    # print(logs)
    # print(type(logs))
    return logs

def filter_logs_by_level(logs: list, level: str) -> list: # функція для фільтрації логів за рівнем.
    return list(filter(lambda log: log["level"].upper() == level.upper(), logs))
  
def count_logs_by_level(logs: list) -> dict: # функція для підрахунку записів за рівнем логування.
    return dict(Counter(log["level"] for log in logs)) # # Витягуємо всі рівні зі списку словників і передаємо в Counter

def display_log_counts(counts: dict): # функція яка форматує та виводить результати.
    # Colorful text
    print("[bold magenta]Welcome to Rich![/bold magenta] :sparkles:") # :sparkles: дозволяє виводити емодзі
    print("[green]This is green[/green] and [yellow]this is yellow[/yellow]")

    # Table Example
    table = Table(title="Top Libraries") # Тут задається назва таблиці

    # Тут задаються назви колонок і шрифт
    table.add_column("Рівень логування", style="cyan", no_wrap=True) # no_wrap=True - перенесення на новий рядок
    table.add_column("Кількість", style="magenta")
    # Тут задаєтся текст колонок рядками
    table.add_row({level}, {count})

# def display_log_counts(counts: dict):
#     print(f"{'Рівень логування':<17} | {'Кількість':<10}")
#     print("-" * 17 + "-|-" + "-" * 10)
    
#     for level, count in counts.items():
#         print(f"{level:<17} | {count:<10}")

if __name__ == "__main__":
    if len(sys.argv) >= 2:
        file_path = sys.argv[1]
        logs = load_logs(file_path)

        # Підраховуємо та виводимо статистику за всіма рівнями
        counts = count_logs_by_level(logs)
        print(counts)

        # Якщо додатково передали рівень (наприклад: py third_task.py log.txt info)
        if len(sys.argv) >= 3:
            level = sys.argv[2]
            filtered_logs = filter_logs_by_level(logs, level)
            print(filtered_logs)
        else:
            print(logs)
