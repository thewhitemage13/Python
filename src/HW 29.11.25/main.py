# Частина 1 + Частина 2

#  Завдання 1 Реалізуйте клас «Автомобіль».
#  Збережіть у класі: назву моделі, рік випуску, виробника, об'єм двигуна, колір машини, ціну. 
#  Реалізуйте методи класу для введення-виведення даних та інших операцій.

# Завдання 1 До вже реалізованого класу «Автомобіль» додайте конструктор та необхідні перевантажені методи

class Car:
    __model = ""
    __year_of_manufacture = ""
    __manufacturer = ""
    __engine_displacement = 0.0
    __color = ""
    __price = 0.0

    def __init__(self, model = None, year_of_manufacture = None, manufacturer = None, engine_displacement = None, color = None, price = None):
        self.Set_model(model)
        self.Set_year_of_manufacture(year_of_manufacture)
        self.Set_manufacturer(manufacturer)
        self.Set_engine_displacement(engine_displacement)
        self.Set_color(color)
        self.Set_price(price)

    def __str__(self):
        return f"\nModel: {self.Get_model()}\nYear of manufacture: {self.Get_year_of_manufacture()}\nManufacturer: {self.Get_manufacturer()}\nEngine Displacement: {self.Get_engine_displacement()}\nColor: {self.Get_color()}\nPrice: {self.Get_price()}"

    def Set_model(self, model):
        self.__model = model
    
    def Get_model(self):
        return self.__model
    
    def Set_year_of_manufacture(self, year_of_manufacture):
        self.__year_of_manufacture = year_of_manufacture

    def Get_year_of_manufacture(self):
        return self.__year_of_manufacture
    
    def Set_manufacturer(self, manufacturer):
        self.__manufacturer = manufacturer
    
    def Get_manufacturer(self):
        return self.__manufacturer
    
    def Set_engine_displacement(self, engine_displacement):
        self.__engine_displacement = engine_displacement

    def Get_engine_displacement(self):
        return self.__engine_displacement
    
    def Set_color(self, color):
        self.__color = color

    def Get_color(self):
        return self.__color
    
    def Set_price(self, price):
        self.__price = price

    def Get_price(self):
        return self.__price
    

car1 = Car("Camry", "2020", "Toyota", 2.5, "White", 25000.0)
car2 = Car("A4", "2019", "Audi", 2.0, "Black", 30000.0)

print(car1)
print(car2)

# car1.__color = "Yellow"
car1.Set_color("Yellow")
print(car1)

# Завдання 2 Реалізуйте клас «Книга». 
# Збережіть у класі: назву книги, рік видання, видавця, жанр, автора, ціну.
#  Реалізуйте методи класу для введення-виведення даних та інших операцій.

# Завдання 2 До вже реалізованого класу «Книга» додайте конструктор та необхідні пере­вантажені методи.

class Book:
    __title = ""
    __year_of_publication = ""
    __publisher = ""
    __genre = ""
    __author = ""
    __price = 0.0

    def __init__(self, title = None, year_of_publication = None, publisher = None, genre = None, author = None, price = None):
        self.Set_title(title)
        self.Set_year_of_publication(year_of_publication)
        self.Set_publisher(publisher)
        self.Set_genre(genre)
        self.Set_author(author)
        self.Set_price(price)

    def __str__(self):
        return f"\nTitle: {self.Get_title()}\nYear of publication: {self.Get_year_of_publication()}\nPublisher: {self.Get_author()}\nGenre: {self.Get_genre()}\nAuthor: {self.Get_author()}\nPrice: {self.Get_price()}\n"

    def Set_title(self, title):
        self.__title = title

    def Get_title(self):
        return self.__title
    
    def Set_year_of_publication(self, year_of_publication):
        self.__year_of_publication = year_of_publication

    def Get_year_of_publication(self):
        return self.__year_of_publication
    
    def Set_publisher(self, publisher):
        self.__publisher = publisher

    def Get_publisher(self):
        return self.__publisher
    
    def Set_genre(self, genre):
        self.__genre = genre

    def Get_genre(self):
        return self.__genre
    
    def Set_author(self, author):
        self.__author = author

    def Get_author(self):
        return self.__author
    
    def Set_price(self, price):
        self.__price = price

    def Get_price(self):
        return self.__price
    

book1 = Book("The Lord of the Rings", "1954", "Allen & Unwin", "Fantasy", "J. R. R. Tolkien", 19.99)
book2 = Book("1984", "1949", "Secker & Warburg", "Dystopian", "George Orwell", 14.50)

print(book1)
print(book2)

# Завдання 3 Реалізуйте клас «Стадіон». 
# Збережіть у класі: назву стадіону, дату відкриття, країну, місто, місткість. 
# Реалізуйте методи класу для введення-виведення даних та інших операцій.

# Завдання 3 До вже реалізованого класу «Стадіон» додайте конструктор та необхідні пере­вантажені методи.

class Stadium:
    __name = ""
    __opening_date = ""
    __country = ""
    __city = ""
    __capacity = 0

    def __init__(self, name = None, opening_date = None, country = None, city = None, capacity = None):
        self.Set_name(name)
        self.Set_opening_date(opening_date)
        self.Set_country(country)
        self.Set_city(city)
        self.Set_capacity(capacity)

    def __str__(self):
        return f"\nName: {self.Get_name()}\nOpening date: {self.Get_opening_date()}\nCountry: {self.Get_country()}\nCity: {self.Get_city()}\nCapacity: {self.Get_capacity()}"

    def Set_name(self, name):
        self.__name = name
    
    def Get_name(self):
        return self.__name
    
    def Set_opening_date(self, opening_date):
        self.__opening_date = opening_date

    def Get_opening_date(self):
        return self.__opening_date
    
    def Set_country(self, country):
        self.__country = country
    
    def Get_country(self):
        return self.__country
    
    def Set_city(self, city):
        self.__city = city

    def Get_city(self):
        return self.__city
    
    def Set_capacity(self, capacity):
        self.__capacity = capacity

    def Get_capacity(self):
        return self.__capacity
    
stadium1 = Stadium("Camp Nou", "1957", "Spain", "Barcelona", 99354)
stadium2 = Stadium("Wembley Stadium", "2007", "England", "London", 90000)

print(stadium1)
print(stadium2)

# Частина 3

# Завдання 1 До вже реалізованого класу «Дріб» додайте статичний метод, 
# який при виклику повертає кількість створених об'єктів класу «Дріб».

class Fraction:
    __total_fraction = 0
    __a = 0
    __b = 0

    def __init__(self, a = None, b = None):
        self.Set_a(a)
        self.Set_b(b)
        Fraction.__total_fraction += 1;
    
    def Set_a(self, a):
        self.__a = a

    def Get_a(self):
        return self.__a
    
    def Set_b(self, b):
        self.__b = b
    
    def Get_b(self):
        return self.__b

    @staticmethod
    def Get_total_fraction():
        return Fraction.__total_fraction
    
fraction1 = Fraction()
fraction2 = Fraction()
fraction3 = Fraction()

print(Fraction.Get_total_fraction())

# Завдання 2 До вже реалізованого класу «Дріб» додайте статичний метод, 
# який при виклику повертає кількість створених об'єктів класу «Дріб».
class TemperatureConverter:
    __count = 0 

    @staticmethod
    def celsius_to_fahrenheit(celsius: float) -> float:
        TemperatureConverter.__count += 1
        return celsius * 9 / 5 + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit: float) -> float:
        TemperatureConverter.__count += 1
        return (fahrenheit - 32) * 5 / 9

    @staticmethod
    def get_count() -> int:
        return TemperatureConverter.__count


print(TemperatureConverter.celsius_to_fahrenheit(0))  
print(TemperatureConverter.fahrenheit_to_celsius(32)) 
print(TemperatureConverter.celsius_to_fahrenheit(100)) 

print("Кількість конвертацій:", TemperatureConverter.get_count()) 


class MetricEnglishConverter:
    @staticmethod
    def meters_to_feet(meters: float) -> float:
        """Конвертація з метрів у фути."""
        return meters * 3.28084

    @staticmethod
    def feet_to_meters(feet: float) -> float:
        """Конвертація з футів у метри."""
        return feet * 0.3048

    @staticmethod
    def centimeters_to_inches(cm: float) -> float:
        """Конвертація з сантиметрів у дюйми."""
        return cm / 2.54

    @staticmethod
    def inches_to_centimeters(inches: float) -> float:
        """Конвертація з дюймів у сантиметри."""
        return inches * 2.54

    @staticmethod
    def kilometers_to_miles(km: float) -> float:
        """Конвертація з кілометрів у милі."""
        return km * 0.621371

    @staticmethod
    def miles_to_kilometers(miles: float) -> float:
        """Конвертація з миль у кілометри."""
        return miles * 1.60934


print(MetricEnglishConverter.meters_to_feet(1))        
print(MetricEnglishConverter.feet_to_meters(3.28084)) 

print(MetricEnglishConverter.centimeters_to_inches(10)) 
print(MetricEnglishConverter.inches_to_centimeters(1))  

print(MetricEnglishConverter.kilometers_to_miles(1))     
print(MetricEnglishConverter.miles_to_kilometers(1))     
