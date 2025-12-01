# Дз 1. 22.11.2025

import random

def task_1():
    print("\nЗадача 1:\n")
    n = 5
    m = 5
    matrix = []

    for i in range(n):
        row = []
        for j in range(m):
            row.append(random.randint(0, 100))
        matrix.append(row)

    print("Исходная матрица:")
    for row in matrix:
        print(row)

    for i in range(n):
        for j in range(i + 1, m):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    print("\nМатрица после обмена относительно главной диагонали:")
    for row in matrix:
        print(row)


def task_2():
    print("\nЗадача 2:\n")
    n = 5
    m = 5
    matrix = []

    for i in range(n):
        row = []
        for j in range(m):
            row.append(random.randint(0, 100))
        matrix.append(row)

    print("Исходная матрица:")
    for row in matrix:
        print(row)

    for i in range(n):
        j_main = i              
        j_side = n - 1 - i    
        matrix[i][j_main], matrix[i][j_side] = matrix[i][j_side], matrix[i][j_main]

    print("\nМатрица после обмена главной и побочной диагоналей:")
    for row in matrix:
        print(row)

def task_3():
    print("\nЗадача 3:\n")
    n = 5
    m = 5
    matrix = []

    for i in range(n):
        row = []
        for j in range(m):
            row.append(random.randint(-100, 100))
        matrix.append(row)

    print("Исходная матрица:")
    for row in matrix:
        print(row)

    min_val = 101    
    max_val = -101   
    min_pos = (0, 0)
    max_pos = (0, 0)

    for i in range(n):
        for j in range(m):
            if matrix[i][j] < min_val:
                min_val = matrix[i][j]
                min_pos = (i, j)
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_pos = (i, j)

    print(f"\nМинимальный элемент: {min_val}, позиция: {min_pos}")
    print(f"Максимальный элемент: {max_val}, позиция: {max_pos}")

    flat = []
    for i in range(n):
        for j in range(m):
            flat.append(matrix[i][j])

    min_index = min_pos[0] * n + min_pos[1]
    max_index = max_pos[0] * n + max_pos[1]

    start = min(min_index, max_index) + 1
    end = max(min_index, max_index)

    if start >= end:
        total_sum = 0
    else:
        total_sum = sum(flat[start:end])

    print(f"\nСписок (развёрнутая матрица):\n{flat}")
    print(f"Элементы между min и max по порядку: {flat[start:end]}")
    print(f"Сумма элементов между min и max: {total_sum}")

def main():
    task_1()
    task_2()
    task_3()

if __name__ == "__main__":
    main()

# Дз 2. 25.11.2025

#ЧАСТЬ 1

# 1. Маємо три кортежі цілих чисел. Знайдіть елементи, які є у всіх кортежах.
t1 = (1, 2, 3)
t2 = (10, 20, 30, 40, 1, 2)
t3 = (-5, 0, 5, 3, 1, 2)

s1 = set(t1)
s2 = set(t2)
s3 = set(t3)
s4 = set.intersection(s1, s2, s3)

print(s4);

# 2. Маємо три кортежі цілих чисел. Знайдіть елементи, які унікальні для кожного списку.

unique_to_tuple1 = s1 - s2 - s3
unique_to_tuple2 = s2 - s1 - s3
unique_to_tuple3 = s3 - s1 - s2

# Виводимо результати
print(f"Елементи, унікальні для першого кортежу: {unique_to_tuple1}")
print(f"Елементи, унікальні для другого кортежу: {unique_to_tuple2}")
print(f"Елементи, унікальні для третього кортежу: {unique_to_tuple3}")

# 3. Маємо три кортежі цілих чисел. Знайдіть елементи, які є в кожному з кортежів і знаходяться в кожному з них на тій самій позиції.

result = []
min_len = min(len(t1), len(t2), len(t3))

for i in range(min_len):
    if t1[i] == t2[i] == t3[i]:
        result.append(t1[i])

print(result)


# ЧАСТЬ 2

# 1. Створіть програму, що містить інформацію про відомих баскетболістів. Збережіть ПІБ та зріст кожного баскетболіста. Реалізуйте можливість додавати, видаляти, знаходити та змінювати дані. Використовуйте словник для збереження інформації.

#CRUD
players_heights = {
    "Lisa Leslie": 196,        # 6'5"
    "Candace Parker": 193,     # 6'4"
    "Nneka Ogwumike": 188,     # 6'2"
    "Chelsea Gray": 180,       # 5'11"
    "Ticha Penicheiro": 180    # 5'11"
}


#create
new_players = 'LeBron Raymone James'
height = 203
players_heights[new_players] = height

#read
print("READ: \n")

for player, height in players_heights.items():
    print(f"{player:10} {height}")

#update

print("\nUPDATE: \n")


player = 'Lisa Leslie'
new_height = '300'

if(player in players_heights):
    players_heights[player] = new_height

for player, height in players_heights.items():
    print(f"{player:10} {height}")

#delete

print("\DELETE: \n")

player_name = 'Nneka Ogwumike'

if(player_name in players_heights):
    del players_heights[player_name]

for player, height in players_heights.items():
    print(f"{player:10} {height}")

#find

print("\FIND: \n")

find_player_name = 'Chelsea Gray'

if(find_player_name in players_heights):
    print(players_heights[find_player_name])

#replace (замина ключа)

old_name = 'France'
new_name = 'Warsaw'

if(old_name in players_heights):
    value = players_heights.pop(old_name)
    players_heights[new_name] = value
print(players_heights)


# 2. Створіть програму «Англо-французький словник». Збережіть слово англійською та його переклад на французьку. Реалізуйте можливість додавати, видаляти, знахо­дити та змінювати дані. Використовуйте словник для збереження інформації.

print("=== ЗАВДАННЯ 2: Англо-французький словник ===")

eng_fr_dict = {}

count = int(input("Скільки слів додати до словника? "))

for i in range(count):
    eng = input(f"Введіть англійське слово #{i + 1}: ").strip()
    fr = input(f"Введіть його переклад французькою: ").strip()
    eng_fr_dict[eng] = fr

print("\nПоточний словник:")
print(eng_fr_dict)

word_to_find = input("\nВведіть англійське слово для пошуку перекладу: ").strip()
if word_to_find in eng_fr_dict:
    print(f"Переклад слова '{word_to_find}': {eng_fr_dict[word_to_find]}")
else:
    print("Цього слова немає в словнику.")

word_to_update = input("\nВведіть англійське слово, переклад якого треба змінити: ").strip()
if word_to_update in eng_fr_dict:
    new_fr = input("Введіть новий переклад: ").strip()
    eng_fr_dict[word_to_update] = new_fr
    print("Переклад оновлено.")
else:
    print("Цього слова немає в словнику, нічого змінити.")

word_to_delete = input("\nВведіть англійське слово, яке потрібно видалити: ").strip()
if word_to_delete in eng_fr_dict:
    del eng_fr_dict[word_to_delete]
    print("Слово видалено.")
else:
    print("Цього слова немає в словнику, нічого видаляти.")

print("\nСловник після всіх операцій:")
print(eng_fr_dict)


# 3. Створіть програму «Фірма», яка зберігає інформацію про працівників: ПІБ, телефон, корпоративний email, назва посади, номер кабінету, Skype. Реалізуйте можливість додавати, видаляти, знаходити та змінювати дані. Використовуйте словник для збереження інформації.


print("\n=== ЗАВДАННЯ 3: Фірма — працівники ===")

employees = {}

emp_count = int(input("Скільки працівників додати? "))

for i in range(emp_count):
    print(f"\nВведіть дані працівника #{i + 1}:")
    pib = input("ПІБ: ").strip()
    phone = input("Телефон: ").strip()
    email = input("Корпоративний email: ").strip()
    position = input("Назва посади: ").strip()
    office = input("Номер кабінету: ").strip()
    skype = input("Skype: ").strip()

    employees[pib] = {
        "phone": phone,
        "email": email,
        "position": position,
        "office": office,
        "skype": skype
    }

print("\nПоточний список працівників:")
for pib, data in employees.items():
    print(f"\nПІБ: {pib}")
    print(f"Телефон: {data['phone']}")
    print(f"Email: {data['email']}")
    print(f"Посада: {data['position']}")
    print(f"Кабінет: {data['office']}")
    print(f"Skype: {data['skype']}")

find_pib = input("\nВведіть ПІБ працівника для пошуку: ").strip()
if find_pib in employees:
    emp = employees[find_pib]
    print(f"\nЗнайдено працівника {find_pib}:")
    print(f"Телефон: {emp['phone']}")
    print(f"Email: {emp['email']}")
    print(f"Посада: {emp['position']}")
    print(f"Кабінет: {emp['office']}")
    print(f"Skype: {emp['skype']}")
else:
    print("Працівника з таким ПІБ не знайдено.")

update_pib = input("\nВведіть ПІБ працівника, якого потрібно змінити: ").strip()
if update_pib in employees:
    emp = employees[update_pib]
    print("Якщо не хочете змінювати поле — просто натисніть Enter.")
    new_phone = input(f"Новий телефон (старий: {emp['phone']}): ").strip()
    new_email = input(f"Новий email (старий: {emp['email']}): ").strip()
    new_position = input(f"Нова посада (стара: {emp['position']}): ").strip()
    new_office = input(f"Новий кабінет (старий: {emp['office']}): ").strip()
    new_skype = input(f"Новий Skype (старий: {emp['skype']}): ").strip()

    if new_phone:
        emp['phone'] = new_phone
    if new_email:
        emp['email'] = new_email
    if new_position:
        emp['position'] = new_position
    if new_office:
        emp['office'] = new_office
    if new_skype:
        emp['skype'] = new_skype

    print("Дані працівника оновлено.")
else:
    print("Працівника з таким ПІБ немає, змінити нічого не можна.")

delete_pib = input("\nВведіть ПІБ працівника, якого потрібно видалити: ").strip()
if delete_pib in employees:
    del employees[delete_pib]
    print("Працівника видалено.")
else:
    print("Працівника з таким ПІБ немає, нічого видаляти.")

print("\nСписок працівників після всіх операцій:")
for pib, data in employees.items():
    print(f"\nПІБ: {pib}")
    print(f"Телефон: {data['phone']}")
    print(f"Email: {data['email']}")
    print(f"Посада: {data['position']}")
    print(f"Кабінет: {data['office']}")
    print(f"Skype: {data['skype']}")


# 4. Створіть програму «Книжкова колекція», яка зберігає інформацію про книги: автор, назва книги, жанр, рік випуску, кількість сторінок, видавництво. Реалізуйте можливість додавати, видаляти, знаходити та змінювати дані. Використовуйте словник для збереження інформації.


print("\n=== ЗАВДАННЯ 4: Книжкова колекція ===")

books = {}

book_count = int(input("Скільки книг додати до колекції? "))

for i in range(book_count):
    print(f"\nВведіть дані книги #{i + 1}:")
    title = input("Назва книги: ").strip()
    author = input("Автор: ").strip()
    genre = input("Жанр: ").strip()
    year = input("Рік випуску: ").strip()
    pages = input("Кількість сторінок: ").strip()
    publisher = input("Видавництво: ").strip()

    books[title] = {
        "author": author,
        "genre": genre,
        "year": year,
        "pages": pages,
        "publisher": publisher
    }

print("\nПоточна книжкова колекція:")
for title, b in books.items():
    print("\n--------------------")
    print(f"Назва: {title}")
    print(f"Автор: {b['author']}")
    print(f"Жанр: {b['genre']}")
    print(f"Рік: {b['year']}")
    print(f"Сторінок: {b['pages']}")
    print(f"Видавництво: {b['publisher']}")

find_title = input("\nВведіть назву книги для пошуку: ").strip()
if find_title in books:
    b = books[find_title]
    print(f"\nЗнайдено книгу '{find_title}':")
    print(f"Автор: {b['author']}")
    print(f"Жанр: {b['genre']}")
    print(f"Рік: {b['year']}")
    print(f"Сторінок: {b['pages']}")
    print(f"Видавництво: {b['publisher']}")
else:
    print("Такої книги немає в колекції.")

update_title = input("\nВведіть назву книги, яку потрібно змінити: ").strip()
if update_title in books:
    b = books[update_title]
    print("Якщо не хочете змінювати поле — просто натисніть Enter.")
    new_author = input(f"Новий автор (старий: {b['author']}): ").strip()
    new_genre = input(f"Новий жанр (старий: {b['genre']}): ").strip()
    new_year = input(f"Новий рік (старий: {b['year']}): ").strip()
    new_pages = input(f"Нова кількість сторінок (стара: {b['pages']}): ").strip()
    new_publisher = input(f"Нове видавництво (старе: {b['publisher']}): ").strip()

    if new_author:
        b['author'] = new_author
    if new_genre:
        b['genre'] = new_genre
    if new_year:
        b['year'] = new_year
    if new_pages:
        b['pages'] = new_pages
    if new_publisher:
        b['publisher'] = new_publisher

    print("Дані про книгу оновлено.")
else:
    print("Такої книги немає в колекції, змінювати нічого не можна.")

delete_title = input("\nВведіть назву книги, яку потрібно видалити: ").strip()
if delete_title in books:
    del books[delete_title]
    print("Книгу видалено.")
else:
    print("Такої книги немає в колекції, нічого видаляти.")

print("\nКнижкова колекція після всіх операцій:")
for title, b in books.items():
    print("\n--------------------")
    print(f"Назва: {title}")
    print(f"Автор: {b['author']}")
    print(f"Жанр: {b['genre']}")
    print(f"Рік: {b['year']}")
    print(f"Сторінок: {b['pages']}")
    print(f"Видавництво: {b['publisher']}")
