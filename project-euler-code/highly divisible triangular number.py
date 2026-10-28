import math

def triangular(n):
    num = (n + 1) * n / 2
    return int(num)

def factor_check(x):
    factors = set()
    for i in range( 1, int(math.sqrt(x)) + 1):
        if x % i == 0:
            factors.add(i)
            factors.add(x // i)
    return len(sorted(list(factors)))

found = False
a = 100
while found == False:
    number = triangular(a)
    factor = factor_check(number)
    print(number, factor)
    if factor >= 500:
        found = True
        print(f'Found: {number} has {factor} factors.')
    else:
        a += 1