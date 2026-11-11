def collatz(n):
    counter = 1
    while n != 1:
        if n % 2 == 0:
            n = n / 2
            counter += 1
        elif n % 2 == 1:
            n = 3 * n + 1
            counter += 1
    return counter

first = collatz(1)
largest = dict(num = 1, count = first)
for i in range(3, 1000000):
    if collatz(i) > largest['count']:
        largest['num'] = i
        largest['count'] = collatz(i)
print(largest['num'])