import pickle

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person name = {self.name} age = {self.age}"
    
p = Person("Tom", 22)

with open('person.pkl', 'wb') as file:
    pickle.dump(p, file)


with open("person.pkl", "rb") as file:
    p2 = pickle.load(file)


print(p2)