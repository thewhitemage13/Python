# Частина 2

# Завдання 1 Напишіть програму, яка відкриває файл data.txt і замінює в ньому всі 
# входження слова "Python" на "Java", потім зберігає зміни в тому самому файлі.

import re

def replace_python_with_java_case_insensitive(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    content = re.sub(r"python", "Java", content, flags=re.IGNORECASE)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    replace_python_with_java_case_insensitive("data.txt")
    print("Заміна завершена (без урахування регістру).")

# Завдання 2
# Напишіть програму, яка відкриває файл data.txt, підраховує 
# кількість символів у кожному рядку і записує результати в новий 
# файл char_count.txt у форматі "Рядок X: Y символів".

def count_chars_per_line(input_file: str, output_file: str):
    with open(input_file, "r", encoding="utf-8") as infile, \
         open(output_file, "w", encoding="utf-8") as outfile:

        for index, line in enumerate(infile, start=1):
            char_count = len(line.rstrip("\n"))
            outfile.write(f"Рядок {index}: {char_count} символів\n")


if __name__ == "__main__":
    count_chars_per_line("data.txt", "char_count.txt")
    print("Підрахунок символів завершено успішно.")

# Завдання 3
# Напишіть програму, яка порівнює два файли (old_version.txt і new_version.txt) 
# і створює файл differences.txt, у якому вказуються рядки, присутні в одному файлі, 
# але відсутні в іншому.

def compare_files(old_file: str, new_file: str, out_file: str):
    with open(old_file, "r", encoding="utf-8") as f:
        old_lines = {line.rstrip("\n") for line in f}

    with open(new_file, "r", encoding="utf-8") as f:
        new_lines = {line.rstrip("\n") for line in f}

    only_in_old = sorted(old_lines - new_lines)
    only_in_new = sorted(new_lines - old_lines)

    with open(out_file, "w", encoding="utf-8") as out:
        out.write("Рядки, які є в old_version.txt, але відсутні в new_version.txt:\n")
        if only_in_old:
            for line in only_in_old:
                out.write(line + "\n")
        else:
            out.write("(немає)\n")

        out.write("\nРядки, які є в new_version.txt, але відсутні в old_version.txt:\n")
        if only_in_new:
            for line in only_in_new:
                out.write(line + "\n")
        else:
            out.write("(немає)\n")


if __name__ == "__main__":
    compare_files("old_version.txt", "new_version.txt", "differences.txt")
    print("Файл differences.txt створено.")


# Завдання 4
# Напишіть програму, яка зчитує два файли (source.txt і words.txt), замінює 
# всі слова зі words.txt у source.txt на *** і зберігає результат у censored.txt.

import re

def censor_words(source_file: str, words_file: str, output_file: str):
    with open(words_file, "r", encoding="utf-8") as f:
        banned_words = []
        for line in f:
            w = line.strip()
            if w:
                banned_words.append(w)

    if not banned_words:
        with open(source_file, "r", encoding="utf-8") as src, open(output_file, "w", encoding="utf-8") as out:
            out.write(src.read())
        return

    pattern = r"\b(" + "|".join(map(re.escape, banned_words)) + r")\b"

    with open(source_file, "r", encoding="utf-8") as f:
        text = f.read()

    censored_text = re.sub(pattern, "***", text, flags=re.IGNORECASE)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(censored_text)

if __name__ == "__main__":
    censor_words("source.txt", "words.txt", "censored.txt")
    print("Готово: результат записано у censored.txt")


# Завдання 5 Напишіть програму, яка реалізує керування замовленнями інтернет-магазину 
# за допомогою текстового файлу orders.txt. Програма повинна надавати користувачеві меню з можливими діями:
# Додати нове замовлення – користувач вводить номер замовлення, назву товару, кількість і ціну, після чого дані додаються у файл.
# Переглянути всі замовлення – програма завантажує і відображає всі замовлення, збережені у файлі.
# Пошук замовлення за номером – користувач вводить номер замовлення, програма виводить інформацію про нього.
# Оновити замовлення – користувач вводить номер замовлення, програма дає змогу оновити кількість і ціну товару.
# Видалити замовлення – користувач вводить номер замовлення, і програма видаляє його з файлу, якщо він існує.
# Вихід – завершує виконання програми.

from dataclasses import dataclass
from typing import List, Optional

FILE_NAME = "orders.txt"
SEPARATOR = "|"

@dataclass
class Order:
    order_id: str
    product_name: str
    quantity: int
    price: float

    def to_line(self) -> str:
        return f"{self.order_id}{SEPARATOR}{self.product_name}{SEPARATOR}{self.quantity}{SEPARATOR}{self.price}\n"

    @staticmethod
    def from_line(line: str) -> Optional["Order"]:
        line = line.strip()
        if not line:
            return None
        parts = line.split(SEPARATOR)
        if len(parts) != 4:
            return None
        order_id, product_name, quantity_str, price_str = parts
        try:
            return Order(
                order_id=order_id,
                product_name=product_name,
                quantity=int(quantity_str),
                price=float(price_str)
            )
        except ValueError:
            return None


def load_orders(filename: str = FILE_NAME) -> List[Order]:
    orders: List[Order] = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                o = Order.from_line(line)
                if o is not None:
                    orders.append(o)
    except FileNotFoundError:
        pass
    return orders


def save_orders(orders: List[Order], filename: str = FILE_NAME) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        for o in orders:
            f.write(o.to_line())


def find_order(orders: List[Order], order_id: str) -> Optional[Order]:
    for o in orders:
        if o.order_id == order_id:
            return o
    return None


def input_int(prompt: str, min_value: int = 1) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if value < min_value:
                print(f"Значення має бути >= {min_value}.")
                continue
            return value
        except ValueError:
            print("Некоректне число. Спробуйте ще раз.")


def input_float(prompt: str, min_value: float = 0.0) -> float:
    while True:
        try:
            value = float(input(prompt).strip().replace(",", "."))
            if value < min_value:
                print(f"Значення має бути >= {min_value}.")
                continue
            return value
        except ValueError:
            print("Некоректне число. Спробуйте ще раз.")


def add_order():
    orders = load_orders()

    order_id = input("Введіть номер замовлення: ").strip()
    if not order_id:
        print("Номер замовлення не може бути порожнім.")
        return

    if find_order(orders, order_id) is not None:
        print("Замовлення з таким номером вже існує.")
        return

    product_name = input("Введіть назву товару: ").strip()
    if not product_name:
        print("Назва товару не може бути порожньою.")
        return

    quantity = input_int("Введіть кількість: ", min_value=1)
    price = input_float("Введіть ціну (за 1 шт): ", min_value=0.0)

    orders.append(Order(order_id, product_name, quantity, price))
    save_orders(orders)
    print("Замовлення додано ✅")


def view_orders():
    orders = load_orders()
    if not orders:
        print("Файл порожній або замовлень немає.")
        return

    print("\n=== ВСІ ЗАМОВЛЕННЯ ===")
    for o in orders:
        total = o.quantity * o.price
        print(f"№{o.order_id} | Товар: {o.product_name} | К-ть: {o.quantity} | Ціна: {o.price:.2f} | Сума: {total:.2f}")
    print("======================\n")


def search_order():
    orders = load_orders()
    order_id = input("Введіть номер замовлення для пошуку: ").strip()
    o = find_order(orders, order_id)
    if o is None:
        print("Замовлення не знайдено.")
        return

    total = o.quantity * o.price
    print(f"Знайдено: №{o.order_id} | Товар: {o.product_name} | К-ть: {o.quantity} | Ціна: {o.price:.2f} | Сума: {total:.2f}")


def update_order():
    orders = load_orders()
    order_id = input("Введіть номер замовлення для оновлення: ").strip()

    o = find_order(orders, order_id)
    if o is None:
        print("Замовлення не знайдено.")
        return

    print(f"Поточні дані: Товар: {o.product_name} | К-ть: {o.quantity} | Ціна: {o.price:.2f}")
    new_quantity = input_int("Введіть нову кількість: ", min_value=1)
    new_price = input_float("Введіть нову ціну (за 1 шт): ", min_value=0.0)

    o.quantity = new_quantity
    o.price = new_price

    save_orders(orders)
    print("Замовлення оновлено ✅")


def delete_order():
    orders = load_orders()
    order_id = input("Введіть номер замовлення для видалення: ").strip()

    before = len(orders)
    orders = [o for o in orders if o.order_id != order_id]
    after = len(orders)

    if before == after:
        print("Замовлення не знайдено.")
        return

    save_orders(orders)
    print("Замовлення видалено ✅")


def menu():
    while True:
        print("=== МЕНЮ ===")
        print("1. Додати нове замовлення")
        print("2. Переглянути всі замовлення")
        print("3. Пошук замовлення за номером")
        print("4. Оновити замовлення")
        print("5. Видалити замовлення")
        print("0. Вихід")

        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            search_order()
        elif choice == "4":
            update_order()
        elif choice == "5":
            delete_order()
        elif choice == "0":
            print("Вихід з програми.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    menu()

# Частина 2

import math

class Circle:
    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радіус має бути > 0.")
        self.__radius = float(radius)

    @property
    def radius(self) -> float:
        return self.__radius

    @radius.setter
    def radius(self, value: float):
        value = float(value)
        if value <= 0:
            raise ValueError("Радіус має бути > 0.")
        self.__radius = value

    def length(self) -> float:
        return 2 * math.pi * self.__radius

    def area(self) -> float:
        return math.pi * self.__radius ** 2

    def __eq__(self, other) -> bool:
        if not isinstance(other, Circle):
            return NotImplemented
        return self.__radius == other.__radius

    def __lt__(self, other) -> bool:
        if not isinstance(other, Circle):
            return NotImplemented
        return self.length() < other.length()

    def __le__(self, other) -> bool:
        if not isinstance(other, Circle):
            return NotImplemented
        return self.length() <= other.length()

    def __gt__(self, other) -> bool:
        if not isinstance(other, Circle):
            return NotImplemented
        return self.length() > other.length()

    def __ge__(self, other) -> bool:
        if not isinstance(other, Circle):
            return NotImplemented
        return self.length() >= other.length()

    def __scale(self, k: float) -> float:
        k = float(k)
        new_r = self.__radius * (1 + k)
        if new_r <= 0:
            raise ValueError("Після зміни радіус має залишатися > 0.")
        return new_r

    def __add__(self, k: float):
        new_circle = Circle(self.__radius)
        new_circle.radius = new_circle.__scale(k)
        return new_circle

    def __sub__(self, k: float):
        new_circle = Circle(self.__radius)
        new_circle.radius = new_circle.__scale(-k)
        return new_circle

    def __iadd__(self, k: float):
        self.radius = self.__scale(k)
        return self

    def __isub__(self, k: float):
        self.radius = self.__scale(-k)
        return self

    def __str__(self):
        return f"Circle(R={self.__radius:.2f}, L={self.length():.2f})"


if __name__ == "__main__":
    c1 = Circle(10)
    c2 = Circle(10)
    c3 = Circle(15)

    print(c1 == c2)    
    print(c1 < c3)    
    print(c3 > c2)      

    c4 = c1 + 0.2       
    print(c1, c4)

    c1 += 0.5          
    print("Після += :", c1)

    c1 -= 0.1          
    print("Після -= :", c1)


# Завдання 2
# Створіть клас Complex (Комплексне число). Докладніше про комплексне число ви зможете дізнатися за посиланням.
# Створіть перевантажені оператори для реалізації арифметичних операцій для роботи з комплексними числами (операції +, -, *, /).

class Complex:
    def __init__(self, re: float = 0.0, im: float = 0.0):
        self.__re = float(re)
        self.__im = float(im)

    @property
    def re(self) -> float:
        return self.__re

    @property
    def im(self) -> float:
        return self.__im

    def __add__(self, other):
        if isinstance(other, Complex):
            return Complex(self.__re + other.__re, self.__im + other.__im)
        if isinstance(other, (int, float)):
            return Complex(self.__re + float(other), self.__im)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, Complex):
            return Complex(self.__re - other.__re, self.__im - other.__im)
        if isinstance(other, (int, float)):
            return Complex(self.__re - float(other), self.__im)
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, Complex):
            a, b = self.__re, self.__im
            c, d = other.__re, other.__im
            return Complex(a * c - b * d, a * d + b * c)
        if isinstance(other, (int, float)):
            k = float(other)
            return Complex(self.__re * k, self.__im * k)
        return NotImplemented

    def __truediv__(self, other):
        if isinstance(other, Complex):
            a, b = self.__re, self.__im
            c, d = other.__re, other.__im
            denom = c * c + d * d
            if denom == 0:
                raise ZeroDivisionError
            return Complex((a * c + b * d) / denom, (b * c - a * d) / denom)
        if isinstance(other, (int, float)):
            k = float(other)
            if k == 0:
                raise ZeroDivisionError
            return Complex(self.__re / k, self.__im / k)
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __rsub__(self, other):
        if isinstance(other, (int, float)):
            return Complex(float(other) - self.__re, -self.__im)
        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            a, b = float(other), 0.0
            c, d = self.__re, self.__im
            denom = c * c + d * d
            if denom == 0:
                raise ZeroDivisionError
            return Complex((a * c + b * d) / denom, (b * c - a * d) / denom)
        return NotImplemented

    def __str__(self):
        sign = "+" if self.__im >= 0 else "-"
        return f"{self.__re}{sign}{abs(self.__im)}i"

    def __repr__(self):
        return f"Complex({self.__re}, {self.__im})"

if __name__ == "__main__":
    z1 = Complex(3, 4)
    z2 = Complex(1, -2)

    print(z1)
    print(z2)

    print(z1 + z2)
    print(z1 - z2)
    print(z1 * z2)
    print(z1 / z2)

    print(z1 + 5)
    print(5 + z1)

    print(z1 - 2)
    print(2 - z1)

    print(z1 * 3)
    print(3 * z1)

    print(z1 / 2)
    print(2 / z1)


# Завдання 3
# Створіть клас Airplane (Літак). За допомогою перевантаження операторів, реалі­зуйте:
# перевірку на рівність типів літаків (операція ==);
# збільшення та зменшення пасажирів у салоні літака (операції +, -, +=, -=);
# порівняння двох літаків за максимально можливою кількістю пасажирів на борту (операції >, <, <=, >=).

class Airplane:
    def __init__(self, plane_type: str, max_passengers: int, passengers: int = 0):
        if max_passengers <= 0:
            raise ValueError
        if passengers < 0 or passengers > max_passengers:
            raise ValueError
        self.__plane_type = str(plane_type)
        self.__max_passengers = int(max_passengers)
        self.__passengers = int(passengers)

    @property
    def plane_type(self) -> str:
        return self.__plane_type

    @property
    def max_passengers(self) -> int:
        return self.__max_passengers

    @property
    def passengers(self) -> int:
        return self.__passengers

    def __eq__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.__plane_type == other.__plane_type

    def __lt__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.__max_passengers < other.__max_passengers

    def __le__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.__max_passengers <= other.__max_passengers

    def __gt__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.__max_passengers > other.__max_passengers

    def __ge__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.__max_passengers >= other.__max_passengers

    def __add__(self, value: int):
        if not isinstance(value, int):
            return NotImplemented
        new_count = self.__passengers + value
        if new_count < 0 or new_count > self.__max_passengers:
            raise ValueError
        return Airplane(self.__plane_type, self.__max_passengers, new_count)

    def __sub__(self, value: int):
        if not isinstance(value, int):
            return NotImplemented
        new_count = self.__passengers - value
        if new_count < 0 or new_count > self.__max_passengers:
            raise ValueError
        return Airplane(self.__plane_type, self.__max_passengers, new_count)

    def __iadd__(self, value: int):
        if not isinstance(value, int):
            return NotImplemented
        new_count = self.__passengers + value
        if new_count < 0 or new_count > self.__max_passengers:
            raise ValueError
        self.__passengers = new_count
        return self

    def __isub__(self, value: int):
        if not isinstance(value, int):
            return NotImplemented
        new_count = self.__passengers - value
        if new_count < 0 or new_count > self.__max_passengers:
            raise ValueError
        self.__passengers = new_count
        return self

    def __str__(self):
        return f"Airplane(type={self.__plane_type}, passengers={self.__passengers}/{self.__max_passengers})"


if __name__ == "__main__":
    a1 = Airplane("Boeing 737", 189, 100)
    a2 = Airplane("Boeing 737", 215, 50)
    a3 = Airplane("Airbus A320", 180, 120)

    print(a1 == a2)
    print(a1 == a3)

    print(a1 > a3)
    print(a3 <= a2)

    a4 = a1 + 20
    print(a1)
    print(a4)

    a1 += 30
    print(a1)

    a1 -= 10
    print(a1)

    a5 = a1 - 50
    print(a5)
