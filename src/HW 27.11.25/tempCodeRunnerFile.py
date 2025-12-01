def fibonacci_in_range(start, end):
    a, b = 0, 1
    while a < end:
        if a >= start:
            yield a
        a, b = b, a + b

start_range = 10
end_range = 100


for number in fibonacci_in_range(start_range, end_range):
    print (number)