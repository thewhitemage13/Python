# pass - разрешает оставить пустым

# class Car:
#     pass 

# car1 = Car()
# print(dir(car1))

class Car:
    name = ""
    model = ""
    year = 0
    vin = ""

    def __init__(self, name = "", model = "", year = 0, vin = None) -> None:
        self.name = name
        self.model = model
        self.year = year
        self.vin = vin

    # def __init__(self, name, model, year, vin) -> None:
    #     self.name = name
    #     self.model = model
    #     self.year = year
    #     self.vin = vin
    
    # def __init__(self):
    #     pass

    def PrintCar(self):
        print(
            f"\nCar Name: {self.name}, Model: {self.model}, Year {self.year}, VIN: {self.vin} \n"
            )

    def __str__(self):
        return f"\nCar Name: {self.name}, Model: {self.model}, Year {self.year}, VIN: {self.vin} \n"  

    def InitCar(self, name, model, year, vin):
        self.name = name
        self.model = model
        self.year = year
        self.vin = vin

    def __del__(self):
        print(
            f"\nDeleting Car Name: {self.name}, Deleting Model: {self.model}, Deleting Year {self.year}, Deleting VIN: {self.vin} \n"
            )

car1 = Car()
# print("Model: " + car1.model)
# car1.InitCar("BMW", "X5", 2020, "1234HG345")
# car1.PrintCar()
print(car1)


