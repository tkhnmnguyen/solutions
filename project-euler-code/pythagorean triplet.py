def pythag(m, n, k):
    a = (m ** 2 - n ** 2) * k
    b = (2 * m * n) * k
    c = (m ** 2 + n ** 2) * k
    if a + b + c == 1000:
        print(a, b, c)

for x in range(1, 100):
    for y in range(1, 100):
        for z in range(1, 100):
            result = pythag(x, y, z)