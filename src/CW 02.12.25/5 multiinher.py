# class Animal:
#     def __init__(self, name):
#         self.name = name
#         print("Animal Base Class C-TOR")
    
#     def speek(self) -> str:
#         pass

# class Feline:
#     def meow(self):
#         return "Mauuu!"
    
# class Cat(Animal, Feline):
#     def speek(self) -> str:
#         return f"Cat says {self.meow()}"
    
# cat = Cat("CAT")
# print(cat.name, cat.speek())

# MRO - Method Resolution Order


# class A:
#     def say(self):
#         print("I am A class")

# class B:
#     def say(self):
#         print("I am B class")

# class D(A, B):
#     pass

# class D(B, A):
#     pass

# obj = D()
# obj.say()
# # D - > A - > B - > object
# print(D.mro()) # [<class '__main__.D'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>]

#         A
#        / \
#       B   C
#        \ /
#         D

class A:
    def say(self):
        print("I am A class")

    def __int__(self):
        return 5

class B(A):
    def say(self):
        print("I am B class")

class C(A):
    print("I am C class")

class D(B, C):
    def say(self):
        super().say()

print(D.mro())
d = D()
d.say()

print(int(d))