# class Car:
#     model = "" # public (публичный атрибут класса)
#     _year = 0 # protected (защищенный стрибут класса)
#     __vin = "" # private (приватный стрибут класса)

# car1 = Car()
# car1.model = "Ford"
# print(car1.model)

# car1._year = 2010
# print(car1._year)

# car1.__vin = "123FF4456"
# print(car1.__vin)

class Car:
    name = ""
    model = ""
    year = 0
    vin = ""

    def __init__(self, name = "", model = "", year = 0, vin = None) -> None:
        self.name = name
        self._model = model
        self.__year = year
        self.__vin = vin

    def __str__(self):
        return f"\nCar Name: {self.name}, Model: {self._model}, Year {self.__year}, VIN: {self.__vin} \n"  
    
    def Get_year(self):
        return self.__year
    
    def Set_year(self, year):
        self.__year = year

# car1 = Car("BMW", "X5", 2020, "1234HG345")
# print(car1)
# car1.__vin = "Hello"
# print(car1.__vin)
# print(car1)

car1 = Car("BMW", "X5", 2020, "1234HG345")
car1.Set_year(2022)
print(car1)


'''Завдання 2 Створіть клас «Місто». Збережіть у класі: назву міста, назву регіону, назву країни, кількість жителів у місті, поштовий індекс міста, телефонний код міста. Реалізуйте методи класу для введення-виведення даних та інших операцій. До вже реалізованого класу «Людина» додайте конструктор та необхідні пере­вантажені методи.'''


class City:
    __name = ""
    __region = ""
    __country = ""
    __residents = 0
    __index = ""
    __area_code = ""

    def __init__(self, name = None, region = None, country = None, residents = 0, index = None, area_code = None):
        self.Set_name(name)
        self.__region = region
        self.__country = country
        self.__residents = residents
        self.__index = index
        self.__area_code = area_code

    def __str__(self):
        return f"\nName: {self.__name},\nRegion: {self.__region},\nCountry: {self.__country}, \nResidents: {self.__residents}, \nIndex: {self.__index}, \nArea Code: {self.__area_code}\n"  
    
    def Set_name(self, name):
        self.__name = name

    def Get_name(self):
        return self.__name
    

    
city1 = City("Kiliya", "Odesa", "Ukrain", 1000000, "65000", "48")
print(city1)
city1.__name = "Izmail"
print(city1)