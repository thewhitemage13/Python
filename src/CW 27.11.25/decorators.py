# # Декораторы - это функция которая принимает функцию как аргумент и возращает функцыю
# # с расширенным функционалом 
# def decorator(func):
#     def wrapper():
#         print("Function start")
#         func()
#         print("Function end")
#     return wrapper

# @decorator
# def hello(): 
#     print("Hello")

# # result = decorator(hello) # Без синтаксиса декоратора
# # result()

# hello()

def decorator_factory(pre, post):
    def decorator(func):
        def wrapper():
            pre()
            func()
            post()
        return wrapper
    return decorator

def pre():
    print("----------------------------------------")

def post():
    print("----------------------------------------")

@decorator_factory(pre, post)
def hello(): 
    print("Hello")

hello()

import time
print(time.ctime())
print(time.time())
#datetime module
import datetime

print(datetime.datetime.now())
print(datetime.datetime.today().year)
print(datetime.datetime.today().month)
print(datetime.datetime.today().day)
print(datetime.datetime.today())
print(datetime.datetime.today().hour)
print(datetime.datetime.today().minute)
print(datetime.datetime.today().second)
