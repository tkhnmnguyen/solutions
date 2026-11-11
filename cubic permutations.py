from itertools import permutations

def cube(n):
    return n**3

def permute(n):
    return list(set([int(digit) for digit in str(n)]))

def new_num(n):
    x = list(permutations(str(n)))
    return [int(''.join(i)) for i in set(x)]

y = permute(cube(27))
print(new_num(y))