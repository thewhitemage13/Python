def plus(a, b): # передача параметров с позицией 
    return a + b

print(plus(2, 2))


def my_sum(*args):
    print(args)

my_sum(5, 6, 4)

def my_sum1(**kwargs): # ключевые аргументы
    print(kwargs)

my_sum1(x = 1, y = 2)
print("Hello", "World", sep="**", end="\n")


def my_func(a, b, *args, **kwargs):
    print(a + b)
    print(sum(args))
    # print(sum(kwargs.values()))
    if 'x' in kwargs.keys() and 'y' in kwargs.keys():
        print(kwargs['x'] + kwargs['y'])
    else:
        print("Wrong arg")

my_func(1, 2, 1, 2, 3, 4, 5, x = 10, y = 20)

# Лямбда функции

square = lambda x: x**2
print(square(7))


averange = lambda a, b, c: (a + b + c) / 3
print(averange(2, 4, 7))

averange = lambda *args: sum(args) / len(args)
print(averange(2, 4, 7))


# Написать лямюбда функцию для расчета процента от числа

number = 100;
proc = 50;
proc_ot_chisla = lambda number, proc: (number * proc) / 100
print(proc_ot_chisla(number, proc))


words = ["banana", "apple", "durian", "cherry", "cat"]

print(sorted(words, key=lambda w: len(w)))

numbers = [1, 2, 3, 4, 5]

#1
print(list(map(lambda x: x**2, range(1, 6))))

#2
square = list(map(lambda number: number**2, numbers))
print(square)