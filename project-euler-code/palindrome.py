def multiply(a, b):
    return a * b
def palindrome(x):
    res = str(x) == str(x)[::-1]
    if res == True:
        print("The original number is ", str(x))
        print("Is the original number is palindrome?" + str(res))
for n in range(101, 1000, 2):
    for m in range(n, 1000, 2):
        mul = multiply(n, m)
        str(mul)
        palindrome(mul)






