"""
try: - блок где возможны исключения

except: - обработка определенного исключения

else: - выполняется, еслм не было исключения в блоке try

finally: - выполняется в любом случае

"""

# def divide(a, b):
#     try:
#         result = a/b
#     except ZeroDivisionError:
#         return "Div by 0"
#     except TypeError:
#         return "Type Error"
#     else:
#         return result
#     finally:
#         print("Block finally")

class CustomError(Exception):
    def __init__(self, message):
        self.message = message

    def __str__(self):
        return f"Custom Error: {self.message}"


def divide(a, b):
    try:
        if a > 10:
            raise ValueError("a > 10")
        result = a/b
    except Exception as e:
        return f"Type exception {e}"
    except ValueError as e:
        return e
    else:
        return result
    finally:
        print("Block finally")

print("====================")
print(divide(13, 6))
print("====================")
print(divide(3, 0))
print("====================")
print(divide(2, 'a'))
