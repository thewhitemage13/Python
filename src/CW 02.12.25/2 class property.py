class Car:
    def __init__(self, model = None, year = None, vin = None):
        self.__model = model
        self.__year = year
        self.__vin = vin

    def __str__(self):
        return f"Model: {self.__model}, Year: {self.__year}, Vin: {self.__vin}"

    @property
    def model(self):
        return self.__model
    
    @model.setter
    def model(self, value):
        self.__model = value
        
# car1 = Car()
# car1.model = "BMW"
# print(car1.model)

"""Створіть клас «Країна». Збережіть у класі: назву країни, назву континенту, кількість жителів країни, телефонний код країни, назву столиці, назву міст країни у вигляды властивостей (@property). Реалізуйте ряд конструкторів класу для створення об'єктів класу різними способами."""

class Country:
    def __init__(self, country_name = None, continent = None, population = None,  code = None, capital = None, cities_name = None):
        self.__country_name = country_name
        self.__continent = continent
        self.__population = population
        self.__code = code
        self.__capital = capital
        self.__cities_name = cities_name

    @classmethod
    def from_string(cls, city_string): #cls - ссылка на сам класс
        ountry_name, continent, population, code, capital, cities_name = city_string.split("-")
        # return Car(model, year, vin)
        return cls(ountry_name, continent, int(population), code, capital, cities_name)
    
    def __str__(self, ):
        return f"Country Name: {self.country_name}, Continent: {self.continent}, Population: {self.population}, Code: {self.code} ,Capital: {self.capital}, Cities Name: {self.cities_name}"
    
    @classmethod
    def from_code(cls, code):
        return cls("", "", 0, code, "", "")

    @property
    def country_name(self):
        return self.__country_name
    
    @country_name.setter
    def country_name(self, value):
        self.__country_name = value

    @property
    def continent(self):
        return self.__continent
    
    @continent.setter
    def continent(self, value):
        self.__continent = value

    @property
    def population(self):
        return self.__population
    
    @population.setter
    def population(self, value):
        self.__population = value

    @property
    def code(self):
        return self.__code
    
    @code.setter
    def code(self, value):
        self.__code = value

    @property
    def capital(self):
        return self.__capital
    
    @capital.setter
    def capital(self, value):
        self.__capital = value

    @property
    def cities_name(self):
        return self.__cities_name
    
    @cities_name.setter
    def cities_name(self, value):
        self.__cities_name = value



# country1 = Country()
# country1.country_name = "Japan"
# country1.continent = "Asia"
# country1.population = 125.7  
# country1.code = "JP"
# country1.capital = "Tokyo"
# country1.cities_name = ["Tokyo", "Osaka", "Kyoto", "Nagoya"]

# print("Country:", country1.country_name)
# print("Continent:", country1.continent)
# print("Population (mln):", country1.population)
# print("Code:", country1.code)
# print("Capital:", country1.capital)
# print("Major cities:", ", ".join(country1.cities_name))

# country2 = Country.from_code("CA")
# print(country2)


if __name__ == "__main__":
    city1 = Country.from_string(
        "Utopia-Europe-123-PerfectCity-100000-50000-CityA,CityB"
    )
    print(city1)