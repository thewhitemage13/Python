class Car:
    def __init__(self, model = None, year = None, vin = None):
        self.model = model
        self.year = year
        self.vin = vin

    def __str__(self):
        return f"Model: {self.model}, Year: {self.year}, Vin: {self.vin}"
    
    #метод класса
    @classmethod
    def from_string(cls, car_string): #cls - ссылка на сам класс
        model, year, vin = car_string.split("-")
        # return Car(model, year, vin)
        return cls(model, int(year), vin)
    
    @classmethod
    def from_vin(cls, vin):
        return cls("", 0, vin)
    
    # Первый вариант
    # @classmethod
    # def from_dict(cls, data):
    #     return cls(data["model"], data["year"], data["vin"])

    # Второй вариант
    @classmethod
    def from_dict(cls, data):
        return cls(**data)

# car1 = Car("Toyota", 2020, "JE28732uY")
# car1 = Car(vin="testtest")

# print(car1)
# car_string = "Honda-2022-JE28732uY"

# car3 = Car.from_string(car_string)
# car4 = Car.from_vin("JE28732uY")
# print(car3)
# print(car4)

# Створити метод класу для створення об'єкта автомобіля зі словника (dict)
car = {"model": "Nissan", "year": 2000, "vin": "JE28732uY"}
car5 = Car.from_dict(car)
print(car5)