def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)
num = factorial(100)
total = 0
for digit in str(num):
    total = total + int(digit)
print(total)