class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y


    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    # перегрузка + 
    def __add__(self, other):
        if isinstance(other, int) or isinstance(other, float):
            print("+")
            return Vector(self.x + other, self.y + other)
        return Vector(self.x + other.x, self.y + other.y)
    
    def __radd__(self, other):
        return Vector(self.x + other, self.y + other)
    
    def __iadd__(self, other):  # +=
        if isinstance(other, int) or isinstance(other, float):
            self.x += other
            self.y += other
            print("+=")
        else:
            self.x += other.x
            self.y += other.y
        return self

    def __lt__(self, other):
        return self.x < other.x and self.y < other.y
    



v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1 + v2)
print(v1 < v2)
print(v1 + 10)
print(10 + v1)

v2 += 10
print(v2)

# print(v1) # vector(2, 3)

# v2 = eval(v1.__repr__())
# print(v2)

"""арифметичні оператори  та відповідні методи
| Оператор | Метод                       |
| -------- | --------------------------- |
| `+`      | `__add__(self, other)`      |
| `-`      | `__sub__(self, other)`      |
| `*`      | `__mul__(self, other)`      |
| `/`      | `__truediv__(self, other)`  |
| `//`     | `__floordiv__(self, other)` |
| `%`      | `__mod__(self, other)`      |
| `**`     | `__pow__(self, other)`      |"""

""" Операторы сравнения
| Оператор | Метод    |
| -------- | -------- |
| `==`     | `__eq__` |
| `!=`     | `__ne__` |
| `<`      | `__lt__` |
| `<=`     | `__le__` |
| `>`      | `__gt__` |
| `>=`     | `__ge__` |

"""


class A:
    def __int__(self):
        return 42
    
    def __float__(self):
        return 3.14
    
    def __bool__(self):
        return True
    
    def __str__(self):
        return "A class"
    
a = A()
print(float(a))
print(str(a))

"""

Перегрузка [] - доступа по индексу
__getitem__(self, idex)
__setitem__(self, index, value)
__delitem__(self, index)

"""


class Point: 
    def __init__(self, x, y):
        self.coords = [x, y]
    
    def __getitem__(self, index):
        return self.coords[index]
    
    def __setitem__(self, index, value):
        self.coords[index] = value

    def __delitem__(self, index):
        del self.coords[index]
    
p = Point(10, 20)
print(p[0])

p[0] = 50
print(p[0])
print(p.coords)
del p[0]
print(p.coords)

"""Завдання 2
Розробіть додаток, який запитує суму в доларах і курс обміну на євро, потім обчислює суму в євро.
Помістіть перетворення вхідних даних і обчислення результату в блок try.
Перехопіть ValueError для некоректного введення.
Якщо курс обміну дорівнює нулю, до обчислень перевірте цю умову або згенеруйте виняток (наприклад, raise Exception("Курс обміну не може дорівнювати нулю")).
У блоці finally виведіть повідомлення про завершення операції."""

