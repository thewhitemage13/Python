class Car:
    name = "DefaultName"
    model = "DefaultModel"
    year = 2000
    vin = "12343423"

    # def __init__(self, year):
    #     self.year = year

    def __str__(self):
        return f"\nName: {self.name},\nModel: {self.model},\nYear: {self.year},\nVin: {self.vin}\n"  
    
car1 = Car()
car2 = Car()

print(car1, car2)


car1.name = "BMW"
car1.year = 2020
print(car1, car2)

Car.year = 1980
print(car1, car2)
