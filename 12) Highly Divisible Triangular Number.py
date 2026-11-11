from sympy.ntheory import factorint
from numpy import prod

def triangular(n):
    num = (n + 1) * n // 2
    return num

def factors(n):
    x = factorint(n)
    y = x.values()
    z = prod([value + 1 for value in y])
    return z

class Find:
    def __init__(self):
        self.start = 100
    def __iter__(self):
        return self
    def __next__(self):
        b = triangular(self.start)
        self.start += 1
        return b, factors(b)
    __call__ = __next__

c = next(t for t, d in Find() if d > 500)
# (t for t...) is a generator expression so produces a lazy object that yields items one at a time and only runs when iterated
# or called upon by next() not upon execution like list comprehension
print(c)