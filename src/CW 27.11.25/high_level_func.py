# функции высшего порядка - те которые получабт другие функции как аргументы

"""Завдання 3
Для виконання цього завдання обов'язково використовуйте механізм функцій вищого порядку (higher order functions). Створіть функцію, яка перевіряє на парність або непарність передане число. Користувач визначає на що перевіряти (парність або непарність)."""

is_even = lambda n: n % 2 == 0

def is_add(n):
    return n% 2 != 0

def is_odd(n):
    return n% 2 != 0

def check_value(n, func):
    return func(n)

# print(check_value(5, is_even))
print(check_value(5, is_odd))

print(is_even)


