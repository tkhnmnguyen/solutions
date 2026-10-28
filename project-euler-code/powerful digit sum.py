def sum_digits(n):
    total = 0
    for digit in str(n):
        total += int(digit)
    return total
exp = 1
largest = 0
while exp < 100:
    n = 99**exp
    sum = sum_digits(n)
    if sum > largest:
        largest = sum
    exp += 1
print(largest)