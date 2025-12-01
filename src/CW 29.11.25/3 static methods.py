class My_Math:
    @staticmethod
    def Add(a, b):
        return a + b

    @staticmethod
    def Substr(a, b):
        return a - b

p = My_Math.Add(2, 3)
r = My_Math.Substr(7, 6)
print(p, r)

class CarWithCounter:
    __total_cars = 0

    def __init__(self, name = "", model = "", year = 0, vin = None) -> None:
        self.name = name
        self._model = model
        self.__year = year
        self.__vin = vin
        CarWithCounter.__total_cars += 1

    @staticmethod
    def GetTotalCars():
        return CarWithCounter.__total_cars
    
car1 = CarWithCounter("BMW", "X5", 2020, "1234HG345")
car2 = CarWithCounter("BMW", "X5", 2020, "1234HG345")
car3 = CarWithCounter("BMW", "X5", 2020, "1234HG345")

print(CarWithCounter.GetTotalCars())
print(CarWithCounter.__total_cars)