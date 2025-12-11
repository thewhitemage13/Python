from abc import ABC,abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name
        print("Animal Base Class C-TOR")
    
    @abstractmethod
    def speek(self) -> str:
        pass

class Dog(Animal):
    def speek(self):
        return f"{self.name} says Gavv!"
    
class Cat(Animal):
    def speek(self):
        return f"{self.name} says Mauu!"
    
class Bird(Animal):
    def __init__(self, name, wings_span):
        super().__init__(name)
        self.wings_span = wings_span
        print("Bird C-TOR")

    def speek(self):
        return f"{self.name} says Kukareky"

# dog = Dog("Sharick")
# cat = Cat("Tusik")
bird = Bird("Tweet", 20)
print(bird.name, bird.wings_span)
print(bird.speek())

animal = Animal("NoName")
print(animal.name)

# print(dog.speek())
# print(cat.speek())

# animals = [dog, cat]
# for animal in animals:
#     print(animal.speek())