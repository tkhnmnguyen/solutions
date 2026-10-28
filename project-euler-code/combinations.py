ncases, rcases = 0, 0
def factorial(a):
    x = 1
    for i in range(1, a + 1):
        x = x * i
    return x
def combinations(i, j):
    return factorial(i) // (factorial(i - j) * factorial(j))
for n in range(1, 101):
    for r in range(0, n + 1):
        c = int(combinations(n, r))
        if c > 1000000:
            ncases += 1
            rcases += 1
print(ncases, rcases)