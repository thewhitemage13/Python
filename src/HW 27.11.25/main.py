# Завдання 1. Створіть функцію, яка повертає всі непарні числа в діапазоні. 
# Функція приймає початок і кінець діапазону як параметри. 
# Використовуйте механізм генераторів усередині функції.

def my_range(begin, end, step=1):
    while begin <= end:
        yield begin
        begin += step


def task_1(start, finish):
    for i in my_range(start, finish):
        if i % 2 != 0:  
            yield i     

for num in task_1(1, 100):
    print(num, end=' ')

# Завдання 2 Створіть функцію, яка повертає всі значення зі списку, що не перебувають у діапазоні, 
# зазначеному користувачем. Функція приймає список, початок і кінець діапазону як параметри. 
# Використовуйте механізм генераторів усередині функції.

def task_2(values, start, finish):
    for v in values:
        if v < start or v > finish:
            yield v

numbers = [1, 3, 5, 10, 15, 20, 25]

result = task_2(numbers, 5, 20)

for x in result:
    print(x, end=' ')


#Завдання 3 Для виконання цього завдання обов'язково використовуйте механізм функцій вищого порядку 
# (higher order functions). Створіть функцію, що відображає лінію 
# (горизонтальну або вертикальну) з використанням символу, зазначеного користувачем. 
# Користувач визначає символ і яку лінію відображати.

def draw_horizontal(symbol, length):
    print(symbol * length)

def draw_vertical(symbol, length):
    for _ in range(length):
        print(symbol)

def get_line_drawer(line_type):
    if line_type == 'h':
        return draw_horizontal
    elif line_type == 'v':
        return draw_vertical
    else:
        raise ValueError("Невірний тип лінії. Використовуйте 'h' для горизонтальної або 'v' для вертикальної.")

symbol = input("Введіть символ для лінії: ")
length = int(input("Введіть довжину лінії (ціле число): "))
line_type = input("Введіть тип лінії (h - горизонтальна, v - вертикальна): ").lower()
line_drawer = get_line_drawer(line_type)
line_drawer(symbol, length)

# Завдання 4 Створіть функцію, що повертає список з усіма парними числами, від 0 до 100000.
# Використовуючи механізм декораторів, порахуйте скільки секунд знадобилося для обчислення всіх чисел. 
# Відобразіть на екран кількість секунд і всі парні числа від 0 до 100000.

# Завдання 5 Додайте до четвертого завдання можливість передавати межі діапазону для пошуку 
# всіх парних чисел.

import time

def time_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()         
        result = func(*args, **kwargs)
        end_time = time.time()            
        elapsed = end_time - start_time

        print(f"Час виконання: {elapsed:.6f} секунд")
        print("Парні числа в заданому діапазоні:")
        print(result)
        return result  
    return wrapper


@time_decorator
def get_even_numbers(start, finish):
    if start % 2 != 0:
        start += 1
    return list(range(start, finish + 1, 2))

even_numbers = get_even_numbers(0, 100000)

# Частина 2

# Завдання 1 Створіть функцію, яка повертає всі числа Фібоначчі в діапазоні. 
# Функція приймає початок і кінець діапазону як параметри. 
# Використовуйте механізм генераторів усередині функції.

def fibonacci_in_range(start, end):
    a, b = 0, 1
    while a < end:
        if a >= start:
            yield a
        a, b = b, a + b

start_range = 10
end_range = 100


for number in fibonacci_in_range(start_range, end_range):
    print(number)

# Завдання 2 Створіть функцію, яка повертає суму значень елементів списків. 
# Функція приймає два списки. 
# Використовуйте механізм генераторів усередині функції.

import itertools

def sum_of_two_lists(list1, list2):
  combined_elements = itertools.chain(list1, list2)
  return sum(combined_elements)

# Приклад використання
numbers1 = [1, 2, 3]
numbers2 = [4, 5, 6]
total_sum = sum_of_two_lists(numbers1, numbers2)
print(f"Сума елементів обох списків: {total_sum}")


# Завдання 3 Для виконання цього завдання обов'язково використовуйте механізм функцій вищого порядку (higher order functions). 
# Створіть функцію, що зводить значення списку до квадрата або до куба. 
# Користувач визначає, що потрібно зробити (квадрат або куб).

def calculate(list_to_work, function_to_call):
    return [function_to_call(x) for x in list_to_work]

def square(x):
    return x ** 2

def cube(x):
    return x ** 3

numbers = [1, 2, 3, 4, 5]

choice = input("Введіть '2' для квадрата або '3' для куба: ")

if choice == '2':
    result = calculate(numbers, square)
elif choice == '3':
    result = calculate(numbers, cube)
else:
    print("Невірний вибір!")
    result = None

if result is not None:
    print("Початковий список:", numbers)
    print("Результат:", result)


# Завдання 4 Щороку ваша компанія надає різним державним організаціям фінансову звітність. 
# Залежно від організації формати звітності різні. 
# Використовуючи механізм декораторів, вирішіть питання звітності для організацій.

from datetime import date

def base_report():
    return {
        "company": "ТОВ 'TechNova'",
        "year": 2024,
        "income": 1_500_000,
        "expenses": 900_000,
        "profit": 600_000,
        "report_date": date.today().isoformat()
    }

def tax_service_report(func):
    def wrapper():
        data = func()
        report = (
            f"TAX REPORT\n"
            f"Company: {data['company']}\n"
            f"Year: {data['year']}\n"
            f"Income: {data['income']} UAH\n"
            f"Expenses: {data['expenses']} UAH\n"
            f"Profit: {data['profit']} UAH\n"
            f"Date: {data['report_date']}\n"
        )
        return report
    return wrapper

def statistics_service_report(func):
    def wrapper():
        data = func()
        headers = "company,year,income,expenses,profit,report_date"
        values = f"{data['company']},{data['year']},{data['income']},{data['expenses']},{data['profit']},{data['report_date']}"
        return headers + "\n" + values
    return wrapper

def pension_fund_report(func):
    import json

    def wrapper():
        data = func()
        pf_data = {
            "company_name": data["company"],
            "year": data["year"],
            "taxable_profit": data["profit"],
            "report_generated_at": data["report_date"]
        }
        return json.dumps(pf_data, ensure_ascii=False, indent=4)
    return wrapper

@tax_service_report
def report_for_tax_service():
    return base_report()


@statistics_service_report
def report_for_statistics():
    return base_report()


@pension_fund_report
def report_for_pension_fund():
    return base_report()

if __name__ == "__main__":
    print("=== Звіт для податкової ===")
    print(report_for_tax_service())

    print("=== Звіт для служби статистики ===")
    print(report_for_statistics())

    print("=== Звіт для пенсійного фонду ===")
    print(report_for_pension_fund())
