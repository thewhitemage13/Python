# def make_multiplier(n):
#     def multiplier(x):
#         return x * n
#     return multiplier

# mult_by_2 = make_multiplier(2)
# print(mult_by_2(5))


def make_multiplier(n):
    def multiplier(x):
        nonlocal n
        n += 1
        return x * n
    return multiplier

mult_by_2 = make_multiplier(5)
print(mult_by_2(5))
print(mult_by_2(5))
print(mult_by_2(5))
print(mult_by_2(5))
print(mult_by_2(5))

# Створи замикання greet(name), яке повертає функцію, що вітає користувача (наприклад, "Hello, Anna!").

def make_greeting(greet):
    def greeting(name):
        return greet + " " + name + "!"
    return greeting

greet_by_2 = make_greeting("Hello") #Hello 
print(greet_by_2("Anna")) #Anna
print(greet_by_2("Alex"))
print(greet_by_2("Jane"))