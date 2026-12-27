
import re
from typing import Callable

# Функція яка аналізує текст, ідентифікує всі відокремлені дійсні числа і повертає їх як генератор.
def generate_numbers(text: str):
    for match in re.finditer(r"\b\d+\.\d+\b", text): # знаходимо усі збіги по черзі без створення зайвого списку в пам'яті
        yield float(match.group()) # Перетворюємо знайдений рядок на дійсне число


# Функція для підсумовування чисел.
def sum_profit(text: str, func: Callable):
    return sum(generate_numbers(text)) # Викликаємо переданий генератор і одразу підсумовуємо його елементи


# Текст для перевірки містить різні крайові випадки:
# - Валідні дробові числа: 20.12, 12.28, 2.9, 0.2, 5.5 (з крапкою пунктуації)
# - Невалідні (цілі або злиті з текстом): "20.2and", "333.", "2", "or4.4"
text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."


total_income = sum_profit(text, generate_numbers)
print(f"Загальна сума: {total_income}")