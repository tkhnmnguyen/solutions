def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

total = 0
i = 0
while fibonacci(i) < 4000000:
    if fibonacci(i) % 2 == 0:
        total += fibonacci(i)
    i += 1
print(total)
#returns the sum of all even-valued fibonacci numbers under 4mil