# Генератор
for i in range(1, 6):
    print(i, end = ' ')

# def my_range(begin , end, step = 1):
#     while begin <= end:
#         yield begin
#         begin += step

# for i in my_range(1, 6, 2):
#     print(i, end=' ')


"""Завдання 1
Створіть функцію, яка повертає всі парні числа в діапазоні.
Функція приймає початок і кінець діапазону як параметри.
Використовуйте механізм генераторів усередині функції."""

def my_range(begin , end, step = 1):
    while begin <= end:
        yield begin
        begin += step

def task_1(start, finish):
    for i in my_range(start, finish):
        if i % 2 == 0:
            print(i, end=' ')

task_1(1,100)