def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n in cache:
            return cache[n]
        if n == 1:
            return 1
        if n <= 0:
            return 0
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


fib = caching_fibonacci()

print(fib(10))
print(fib(-10))
print(fib(10))
print(fib(-0))
print(fib(-2 +10))

# HW №2

from typing import Callable
import re

def generate_numbers(text: str):
    # створюємо вираз де ми кажемо:
    # \b межа слова - щоб відокремити від тексту і пропустити числа з цифрами
    # \d+ будь яка кількість цифр
    # \. крапка з екрануванням, бо це спецсимвол
    # \d+ будь-яка кількість цифр після крапки
    # \b щоб окреслити межі наших чисел.
    pattern = r"\b\d+\.\d+\b"
    # для того, щоб знаходити необхідні значення враховуючи усі побажання
    matches = re.findall(pattern, text)
    # перебираємо циклом усі значення
    # перевіряє і вертає результат та запам'ятовує попереднє значення
    for match in matches:
        yield float(match)

# приймає текст і функцію-генератор та повертає загальну суму знайдених чисел
def sum_profit(text: str, func: Callable):
    return sum(func(text))

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
print(sum_profit(text, generate_numbers))