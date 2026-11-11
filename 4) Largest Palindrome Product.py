def palindrome(x):
    res = str(x) == str(x)[::-1]
    if res:
        return x
    return False

st, li, la, ste = 101, 1000, 0, 2
for m in range(st, li, ste):
    for n in range(m, li, ste):
        x = palindrome(m * n)
        if x > la:
            la = x
print(la)