# tuple - кортеж впорядковий, индексовий, НЕ зминни дани (immutable)
# list - кортеж впорядковий, индексовий зминни дани (mutable)

# t = 1, 2, 3
# t1 = (1, 2, 3) # кортеж
# print(t, t1)

# l = [1, 2, "hello"]
# t2 = tuple(l)
# print(l, t2)
# print(t2[0])
# # t2[0] = 3; ERROR

# print(t2[0])
# print(type(t2))

#Завдання 1

#1й спомоб
fruits = ("apple", "banana", "orange", "strawberry", "pineapple", "berry", "apple")
fruit = 'apple'
print(fruits.count(fruit))

#2й спомоб
count_fruits = 0;

for f in fruits:
    if fruit == f:
        count_fruits += 1;
print(count_fruits)

#Завдання 2

count_fruits_2 = 0;

for f in fruits:
    if fruit in f: # in - есть в fruit (к примеру слово apple есть в слове pineapple)
        count_fruits_2 += 1;
print(count_fruits_2)

#Завдання 3

# 1

fruits = ("apple", "banana", "orange", "strawberry", "pineapple", "berry", "apple")
inp = "apple"
change_word = "peache"
new_fruits = []

for fruit in fruits:
    if fruit == inp:
        new_fruits.append(change_word)
    else:
        new_fruits.append(fruit)

print(new_fruits)

# 2

cars = ('BMW', 'Tayota', 'Mercedes', 'Mercedes', 'Audi')

car_search = input("Enter car: ")
car_replace = input("Enter replace car: ")

l = list(cars)

for i in range(len(l)):
    if car_search in l[i]:
        l[i] = car_replace

rez = tuple(l)
print(rez)

#3

manufacturers = ('BMW', 'Tayota', 'Mercedes', 'Mercedes', 'Audi')
print(f"current manufacturers: {manufacturers}")

user_manufacturers = input("Enter manufacturers: ")
replace_manufacturers = input("Enter replace: ")

manufacturers_list = list(manufacturers)
for i in range(len(manufacturers_list)):
    if manufacturers_list[i] == user_manufacturers:
        manufacturers_list[i] = replace_manufacturers

manufacturers = tuple(manufacturers_list)
print(f"New tuple of manufacturers: {manufacturers}")


# set - множина. Зминный, не индексований, итеруэмий тип
#frozenset - не зминна множина, НЕ Зминный, не индексований, итеруэмий тип

t = 2, 3, 4, 1, 2, 8, 2, 4
s = set(t)
print(t, '\n', s)
print(len(s))

'''С множествами можно выполнять множество операций: находить объединение, пересечение...
 
len(s) - число элементов в множестве (размер множества).
x in s - принадлежит ли x множеству s.
set.isdisjoint(other) - истина, если set и other не имеют общих элементов.
set == other - все элементы set принадлежат other, все элементы other принадлежат set.
set.issubset(other) или set <= other - все элементы set принадлежат other.
set.issuperset(other) или set >= other - аналогично.
set.union(other, ...) или set | other | ... - объединение нескольких множеств.
set.intersection(other, ...) или set & other & ... - пересечение.
set.difference(other, ...) или set - other - ... - множество из всех элементов set, не принадлежащие ни одному из other.
set.symmetric_difference(other); set ^ other - множество из элементов, встречающихся в одном множестве, но не встречающиеся в обоих.
set.copy() - копия множества.
И операции, непосредственно изменяющие множество:
 
set.update(other, ...); set |= other | ... - объединение.
set.intersection_update(other, ...); set &= other & ... - пересечение.
set.difference_update(other, ...); set -= other | ... - вычитание.
set.symmetric_difference_update(other); set ^= other - множество из элементов, встречающихся в одном множестве, но не встречающиеся в обоих.
set.add(elem) - добавляет элемент в множество.
set.remove(elem) - удаляет элемент из множества. KeyError, если такого элемента не существует.
set.discard(elem) - удаляет элемент, если он находится в множестве.
set.pop() - удаляет первый элемент из множества. Так как множества не упорядочены, нельзя точно сказать, какой элемент будет первым.
set.clear() - очистка множества.'''

# 4

cities = {'Odesa', 'Kyiv', 'Lviv', 'Dnipro'}
towns = {'Voznesensk', 'Bahmut', 'Dobroslav','Lviv'}
# all_cities = cities.union(towns)
all_cities = cities | towns

# print(cities, "\n")
# print(towns, "\n")
# print(all_cities, "\n")

'''Задание 4
Существует два множества, содержащие названия
городов. Необходимо создать третье множество, содержащее названия, которые есть
во втором множестве, но
нет в первом.
'''

#1
only_second = towns.difference(cities);
# print(only_second, "\n")
# print(towns.difference(cities), "\n")

#2
only_second_2 = towns - cities
# print(only_second_2, "\n")


'''Задание 5
Существует два множества, содержащие названия
городов. Необходимо создать третье множество, содержащее уникальные названия для каждого множества.'''

cities = {'Odesa', 'Kyiv', 'Lviv', 'Dnipro', 'Dnipro', 'Bahmut', "Kiliya"}
towns = {'Voznesensk', 'Bahmut', 'Dobroslav','Lviv', 'Lviv', 'Kyiv',}
uniq = cities.symmetric_difference(towns)
print(uniq)

# 2

uniq_2 = ((towns - cities).union(cities - towns))
print(uniq_2)

# dict dictionary не впорядкована не индексована, масив виду ключ-значення

d = {'a': 5, 'b': 2, 7: 'Bill', True: 'Hello', (1,2,3): 'Tom', 'X': [1,2,3], 'a': 7}
# print(d, "\n")
# print(d['X'], "\n")
# print(d[True], "\n")
# d['b'] = (1,2,3)
d['c'] = (1,2,3)

# print(d, "\n")

print(d.keys)

for key, value in d.items():
    print(key, value)

'''Завдання 6
У словнику зберігається набір пар: Назва країни -> Столиця.
Реалізуйте функціональність
за додаванням, видаленням, пошуком, заміною.'''

#CRUD
countries = {'GB': 'London', 'France': 'Paris', 'Germany': 'Berlin', 'RSA': ('Pretoria','Cape Town','Bloemfontein')}

#create
new_country = 'Ukrain'
capital = 'Kyiv'
countries[new_country] = capital

#read

# print(countries)
# for country, capital in countries.items():
#     print(f"{country:10} {capital}")

#update

new_country = 'Germany'
capital = 'Bonn'

if(new_country in countries):
    countries[new_country] = capital

# for country, capital in countries.items():
#     print(f"{country:10} {capital}")

#delete

# country = 'GB'

# if(country in countries):
#     del countries[country]

# for country, capital in countries.items():
#     print(f"{country:10} {capital}")

#find

country_find = 'GB'

if(country_find in countries):
    print(countries[country_find])

#replace (замина ключа)

print(countries)

old_key = 'France'
new_key = 'Warsaw'

if(old_key in countries):
    value = countries.pop(old_key)
    countries[new_key] = value
print(countries)


old_key = 'France'
new_key = 'Warsaw'

if(old_key in countries):
    old_data = countries[old_key]
    del countries[old_key]
    countries[new_key] = old_data

# Классная работа за 27.11.25




