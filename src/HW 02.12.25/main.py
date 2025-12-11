
# Частина 1

# Завдання 1. Створіть клас Device, який містить інформацію про пристрій.
# За допомогою механізму успадкування реалізуйте клас CoffeeMachine (містить інформацію про кавомашину), 
# клас Blender (містить інформацію про блендер), клас MeatGrinder (містить інформацію про м'ясорубку).
# Кожен із класів має містити необхідні для роботи методи.

from abc import ABC, abstractmethod
import math

class Device(ABC):
    def __init__(self, name: str, power: int, manufacturer: str):
        self._name = name
        self._power = power          
        self._manufacturer = manufacturer
        self._is_on = False

    @property
    def name(self):
        return self._name

    @property
    def power(self):
        return self._power

    @property
    def manufacturer(self):
        return self._manufacturer

    @property
    def is_on(self):
        return self._is_on

    def turn_on(self):
        if not self._is_on:
            self._is_on = True
            print(f"{self._name} увімкнено.")
        else:
            print(f"{self._name} вже увімкнено.")

    def turn_off(self):
        if self._is_on:
            self._is_on = False
            print(f"{self._name} вимкнено.")
        else:
            print(f"{self._name} вже вимкнено.")

    @abstractmethod
    def info(self):
        pass


class CoffeeMachine(Device):
    def __init__(self, name: str, power: int, manufacturer: str, water_tank_capacity: float):
        super().__init__(name, power, manufacturer)
        self._water_tank_capacity = water_tank_capacity  
        self._water_level = 0.0

    def fill_water(self, liters: float):
        if liters <= 0:
            print("Кількість води має бути додатною.")
            return
        if self._water_level + liters > self._water_tank_capacity:
            print("Неможливо долити: перевищено місткість резервуара.")
        else:
            self._water_level += liters
            print(f"У баку тепер {self._water_level:.2f} л води.")

    def make_coffee(self, cups: int = 1):
        if not self.is_on:
            print("Спочатку увімкніть кавомашину.")
            return
        water_needed = 0.15 * cups  
        if self._water_level < water_needed:
            print("Недостатньо води для приготування кави.")
            return
        self._water_level -= water_needed
        print(f"Приготовано {cups} чашка(-ок) кави. Залишок води: {self._water_level:.2f} л.")

    def info(self):
        return (f"Кавомашина: {self.name}, потужність: {self.power} Вт, "
                f"виробник: {self.manufacturer}, місткість бака: {self._water_tank_capacity} л, "
                f"рівень води: {self._water_level:.2f} л.")


class Blender(Device):
    def __init__(self, name: str, power: int, manufacturer: str, speed_levels: int):
        super().__init__(name, power, manufacturer)
        self._speed_levels = speed_levels
        self._current_speed = 0

    def set_speed(self, speed: int):
        if speed < 0 or speed > self._speed_levels:
            print(f"Швидкість має бути від 0 до {self._speed_levels}.")
            return
        self._current_speed = speed
        print(f"Швидкість блендера встановлено на {self._current_speed}.")

    def blend(self, seconds: int):
        if not self.is_on:
            print("Спочатку увімкніть блендер.")
            return
        if self._current_speed == 0:
            print("Встановіть швидкість більше 0, щоб почати змішування.")
            return
        print(f"Блендер змішує на швидкості {self._current_speed} протягом {seconds} секунд.")

    def info(self):
        return (f"Блендер: {self.name}, потужність: {self.power} Вт, "
                f"виробник: {self.manufacturer}, кількість швидкостей: {self._speed_levels}, "
                f"поточна швидкість: {self._current_speed}.")


class MeatGrinder(Device):
    """
    Клас м'ясорубки.
    """

    def __init__(self, name: str, power: int, manufacturer: str, max_meat_capacity: float):
        super().__init__(name, power, manufacturer)
        self._max_meat_capacity = max_meat_capacity 

    def grind_meat(self, kg: float):
        if not self.is_on:
            print("Спочатку увімкніть м'ясорубку.")
            return
        if kg <= 0:
            print("Кількість м'яса має бути додатною.")
            return
        if kg > self._max_meat_capacity:
            print(f"Неможливо перемолоти більше ніж {self._max_meat_capacity} кг за один раз.")
            return
        print(f"Перемолото {kg:.2f} кг м'яса.")

    def info(self):
        return (f"М'ясорубка: {self.name}, потужність: {self.power} Вт, "
                f"виробник: {self.manufacturer}, макс. кількість м'яса за цикл: {self._max_meat_capacity} кг.")


coffee_machine = CoffeeMachine("Philips 2200", 1500, "Philips", 1.2)
blender = Blender("Bosch Mixer", 800, "Bosch", 5)
meat_grinder = MeatGrinder("Moulinex Pro", 1800, "Moulinex", 2.0)

coffee_machine.turn_on()
coffee_machine.fill_water(1.0)
coffee_machine.make_coffee(2)
print(coffee_machine.info())
coffee_machine.turn_off()

print()

blender.turn_on()
blender.set_speed(3)
blender.blend(20)
print(blender.info())
blender.turn_off()

print()

meat_grinder.turn_on()
meat_grinder.grind_meat(1.5)
print(meat_grinder.info())
meat_grinder.turn_off()



# Завдання 2. Створіть клас Ship, який містить інформацію про кораблі. 
# За допомогою механізму успадкування реалізуйте клас Frigate (містить інформацію про фрегат), 
# клас Destroyer (містить інформацію про есмінця), клас Cruiser (містить інформацію про крейсер).
# Кожен із класів має містити необхідні для роботи методи.


class Ship(ABC):
    def __init__(self, name: str, displacement: int, crew: int, max_speed: float, country: str):
        self._name = name
        self._displacement = displacement
        self._crew = crew
        self._max_speed = max_speed
        self._country = country
        self._is_at_sea = False
        self._hp = 100  

    @property
    def name(self):
        return self._name

    @property
    def displacement(self):
        return self._displacement

    @property
    def crew(self):
        return self._crew

    @property
    def max_speed(self):
        return self._max_speed

    @property
    def country(self):
        return self._country

    @property
    def hp(self):
        return self._hp

    @property
    def is_at_sea(self):
        return self._is_at_sea

    def sail_out(self):
        if self._is_at_sea:
            print(f"{self._name} вже у морі.")
        else:
            self._is_at_sea = True
            print(f"{self._name} вийшов у море.")

    def return_to_port(self):
        if not self._is_at_sea:
            print(f"{self._name} вже знаходиться в порту.")
        else:
            self._is_at_sea = False
            print(f"{self._name} повернувся до порту.")

    def take_damage(self, amount: int):
        if amount <= 0:
            print("Шкода має бути додатною.")
            return
        self._hp -= amount
        if self._hp <= 0:
            self._hp = 0
            print(f"{self._name} затонув!")
        else:
            print(f"{self._name} отримав {amount} одиниць шкоди. Поточний стан: {self._hp}/100 HP.")

    def repair(self, amount: int):
        if amount <= 0:
            print("Ремонт має бути додатним.")
            return
        if self._hp == 0:
            print(f"{self._name} вже затонув, його не можна відремонтувати.")
            return
        self._hp += amount
        if self._hp > 100:
            self._hp = 100
        print(f"{self._name} відремонтовано на {amount}. Поточний стан: {self._hp}/100 HP.")

    @abstractmethod
    def fire_main_weapon(self):
        pass

    @abstractmethod
    def info(self) -> str:
        pass


class Frigate(Ship):

    def __init__(self, name: str, displacement: int, crew: int, max_speed: float, country: str,
                 asw_system: str):
   
        super().__init__(name, displacement, crew, max_speed, country)
        self._asw_system = asw_system

    def fire_main_weapon(self):
        if self.hp == 0:
            print(f"{self.name} не може стріляти — корабель затонув.")
            return
        print(f"{self.name} запускає протичовнові торпеди з системи {self._asw_system}!")

    def deploy_sonar_buoys(self):
        print(f"{self.name} розкидає гідроакустичні буї для пошуку підводних човнів.")

    def info(self) -> str:
        return (f"Фрегат: {self.name}, водотоннажність: {self.displacement} т, екіпаж: {self.crew}, "
                f"макс. швидкість: {self.max_speed} вузлів, країна: {self.country}, "
                f"ASW-система: {self._asw_system}, HP: {self.hp}/100.")


class Destroyer(Ship):

    def __init__(self, name: str, displacement: int, crew: int, max_speed: float, country: str,
                 missile_count: int):
 
        super().__init__(name, displacement, crew, max_speed, country)
        self._missile_count = missile_count

    def fire_main_weapon(self):
        self.launch_missile()

    def launch_missile(self, amount: int = 1):
        if self.hp == 0:
            print(f"{self.name} не може стріляти — корабель затонув.")
            return
        if amount <= 0:
            print("Кількість ракет має бути додатною.")
            return
        if amount > self._missile_count:
            print(f"Недостатньо ракет. Доступно лише {self._missile_count}.")
            return
        self._missile_count -= amount
        print(f"{self.name} запускає {amount} ракет(у). Залишилось ракет: {self._missile_count}.")

    def info(self) -> str:
        return (f"Есмінець: {self.name}, водотоннажність: {self.displacement} т, екіпаж: {self.crew}, "
                f"макс. швидкість: {self.max_speed} вузлів, країна: {self.country}, "
                f"ракети: {self._missile_count}, HP: {self.hp}/100.")


class Cruiser(Ship):

    def __init__(self, name: str, displacement: int, crew: int, max_speed: float, country: str,
                 main_gun_caliber: int):
 
        super().__init__(name, displacement, crew, max_speed, country)
        self._main_gun_caliber = main_gun_caliber

    def fire_main_weapon(self):
        if self.hp == 0:
            print(f"{self.name} не може стріляти — корабель затонув.")
            return
        print(f"{self.name} веде артилерійський вогонь головним калібром {self._main_gun_caliber} мм!")

    def shore_bombardment(self):
        if self.hp == 0:
            print(f"{self.name} не може вести обстріл — корабель затонув.")
            return
        print(f"{self.name} здійснює артобстріл берегових цілей!")

    def info(self) -> str:
        return (f"Крейсер: {self.name}, водотоннажність: {self.displacement} т, екіпаж: {self.crew}, "
                f"макс. швидкість: {self.max_speed} вузлів, країна: {self.country}, "
                f"головний калібр: {self._main_gun_caliber} мм, HP: {self.hp}/100.")



frigate = Frigate("Hector", 4000, 180, 30.0, "UK", "ASW-2000")
destroyer = Destroyer("Storm", 7000, 280, 32.0, "USA", 48)
cruiser = Cruiser("Titan", 12000, 520, 28.0, "Italy", 203)

frigate.sail_out()
frigate.deploy_sonar_buoys()
frigate.fire_main_weapon()
print(frigate.info())
frigate.take_damage(30)
frigate.repair(15)
frigate.return_to_port()
print()

destroyer.sail_out()
destroyer.fire_main_weapon()   
destroyer.launch_missile(5)
destroyer.take_damage(60)
print(destroyer.info())
print()

cruiser.sail_out()
cruiser.fire_main_weapon()
cruiser.shore_bombardment()
cruiser.take_damage(110)
print(cruiser.info())

# Завдання 3. Запрограмуйте клас Money (об'єкт класу оперує однією валютою) для роботи з грошима.
# У класі мають бути передбачені: поле для зберігання цілої частини грошей (долари, євро, гривні тощо) і поле для зберігання копійок (центи, євроценти, копійки тощо).
# Реалізуйте методи виведення суми на екран, задання значень частин.
# Створіть клас Product для роботи з продуктом або товаром беручи за основу клас Money. Реалізуйте метод для зменшення ціни на задане число.
# Для кожного з класів реалізуйте необхідні методи та поля.

class Money:
    def __init__(self, units: int = 0, cents: int = 0):
        self.__units = 0
        self.__cents = 0
        self.set_amount(units, cents)

    def __normalize(self, total_cents: int):
        if total_cents < 0:
            raise ValueError("Сума грошей не може бути від’ємною.")
        self.__units = total_cents // 100
        self.__cents = total_cents % 100

    def to_cents(self) -> int:
        return self.__units * 100 + self.__cents

    def set_amount(self, units: int, cents: int):
        total_cents = units * 100 + cents
        self.__normalize(total_cents)

    def set_units(self, units: int):
        if units < 0:
            raise ValueError("Ціла частина не може бути від’ємною.")
        total_cents = units * 100 + self.__cents
        self.__normalize(total_cents)

    def set_cents(self, cents: int):
        total_cents = self.__units * 100 + cents
        self.__normalize(total_cents)

    @property
    def units(self) -> int:
        return self.__units

    @property
    def cents(self) -> int:
        return self.__cents

    def print_amount(self):
        print(f"{self.__units} грн {self.__cents:02d} коп")

    def __str__(self):
        return f"{self.__units}.{self.__cents:02d}"

    def add(self, other: "Money"):
        total = self.to_cents() + other.to_cents()
        self.__normalize(total)

    def subtract(self, other: "Money"):
        total = self.to_cents() - other.to_cents()
        if total < 0:
            raise ValueError("Результат не може бути від’ємною сумою.")
        self.__normalize(total)


class Product:
    def __init__(self, name: str, price: Money):
        self.__name = name
        self.__price = Money(price.units, price.cents)

    @property
    def name(self) -> str:
        return self.__name

    @property
    def price(self) -> Money:
        return self.__price

    def set_price(self, price: Money):
        self.__price = Money(price.units, price.cents)

    def reduce_price(self, amount: Money):
        print(f"Зменшуємо ціну товару '{self.__name}' на {amount.units} грн {amount.cents:02d} коп")
        self.__price.subtract(amount)

    def show_info(self):
        print(f"Товар: {self.__name}")
        print("Ціна:", end=" ")
        self.__price.print_amount()


money1 = Money(10, 50)    
money1.print_amount()     

money1.set_amount(5, 150) 
money1.print_amount()     

price = Money(100, 0)  
bread = Product("Хліб пшеничний", price)

bread.show_info()

discount = Money(5, 25)
bread.reduce_price(discount)

bread.show_info()


# Частина 6

# Завдання 1 Створіть базовий клас «Фігура» з методом для підрахунку площі. 
# Створіть похідні класи: прямокутник, коло, прямокутний трикутник, трапеція, 
# зі своїми методами для підрахунку площі.

class Figure(ABC):
    @abstractmethod
    def area(self) -> float:
        pass


class Rectangle(Figure):
    def __init__(self, width: float, height: float):
        self.__width = width
        self.__height = height

    def area(self) -> float:
        return self.__width * self.__height

    def __str__(self):
        return f"Прямокутник (ширина={self.__width}, висота={self.__height})"


class Circle(Figure):
    def __init__(self, radius: float):
        self.__radius = radius

    def area(self) -> float:
        return math.pi * self.__radius ** 2

    def __str__(self):
        return f"Коло (радіус={self.__radius})"


class RightTriangle(Figure):
    def __init__(self, a: float, b: float):
        self.__a = a
        self.__b = b

    def area(self) -> float:
        return (self.__a * self.__b) / 2

    def __str__(self):
        return f"Прямокутний трикутник (a={self.__a}, b={self.__b})"


class Trapezoid(Figure):
    def __init__(self, a: float, b: float, h: float):
        self.__a = a
        self.__b = b
        self.__h = h

    def area(self) -> float:
        return (self.__a + self.__b) / 2 * self.__h

    def __str__(self):
        return f"Трапеція (a={self.__a}, b={self.__b}, h={self.__h})"

figures: list[Figure] = [
    Rectangle(5, 10),
    Circle(3),
    RightTriangle(6, 8),
    Trapezoid(3, 7, 4)
]

for f in figures:
    print(f"{f}: площа = {f.area():.2f}")


# Завдання 2. Для класів із першого завдання перевизначте 
# магічні методи int (повертає площу) та str (повертає інформацію про фігуру).

from abc import ABC, abstractmethod
import math


class Figure(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

    def __int__(self) -> int:
        return int(self.area())


class Rectangle(Figure):
    def __init__(self, width: float, height: float):
        self.__width = width
        self.__height = height

    def area(self) -> float:
        return self.__width * self.__height

    def __str__(self):
        return (f"Прямокутник: ширина = {self.__width}, висота = {self.__height}, "
                f"площа = {self.area():.2f}")


class Circle(Figure):
    def __init__(self, radius: float):
        self.__radius = radius

    def area(self) -> float:
        return math.pi * self.__radius ** 2

    def __str__(self):
        return (f"Коло: радіус = {self.__radius}, "
                f"площа = {self.area():.2f}")


class RightTriangle(Figure):
    def __init__(self, a: float, b: float):
        self.__a = a
        self.__b = b

    def area(self) -> float:
        return (self.__a * self.__b) / 2

    def __str__(self):
        return (f"Прямокутний трикутник: катет a = {self.__a}, катет b = {self.__b}, "
                f"площа = {self.area():.2f}")


class Trapezoid(Figure):
    def __init__(self, a: float, b: float, h: float):
        self.__a = a
        self.__b = b
        self.__h = h

    def area(self) -> float:
        return (self.__a + self.__b) / 2 * self.__h

    def __str__(self):
        return (f"Трапеція: основа a = {self.__a}, основа b = {self.__b}, висота h = {self.__h}, "
                f"площа = {self.area():.2f}")



rect = Rectangle(5, 10)
circle = Circle(3)
tri = RightTriangle(6, 8)
trap = Trapezoid(3, 7, 4)

print(rect)          
print(int(rect))     

print(circle)
print(int(circle))

print(tri)
print(int(tri))

print(trap)
print(int(trap))
