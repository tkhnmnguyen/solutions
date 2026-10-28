factors = []
n = int(input("Enter number: "))
for i in range(1, n):
    if n % i == 0:
        factors.append(i)
non_prime_factors = []
for x in factors:
    for y in range(2, x):
        if x % y == 0:
            non_prime_factors.append(x)
remaining = list(set(factors) - set(non_prime_factors))
remaining.sort()
largest = remaining[len(remaining) - 1]
print("The largest prime factor of", n, "is", largest)
