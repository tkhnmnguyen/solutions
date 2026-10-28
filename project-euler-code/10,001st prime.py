def is_prime(num):
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

def nth_prime(n):
    count = 0
    num = 1
    while count < n:
        num += 1
        if is_prime(num):
            count += 1
    return num

#print(f"The {n}th prime number is {nth_prime(n)}")
x = 1
total = 0
while nth_prime(x) < 2000000:
    total += nth_prime(x)
    x += 1
print(total)