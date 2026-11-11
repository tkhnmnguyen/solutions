def pythagoras(m, n):
    a = m ** 2 - n ** 2
    b = 2 * m * n
    c = m ** 2 + n ** 2

    if a + b + c == 1000:
        return a * b * c
    else:
        return None

for i in range(1, 1000):
    for j in range(1, 1000):
        x = pythagoras(i, j)
        if x is not None:
            print(x)