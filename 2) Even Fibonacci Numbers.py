from functools import cache
from itertools import takewhile

@cache
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)


class Fibonacci:
    def __init__(self):
        self.start = 1
    def __iter__(self):
        return self
    def __next__(self):
        n = fibonacci(self.start)
        self.start += 1
        return n
    __call__ = __next__

print(sum([i for i in takewhile(lambda x: x <= 4000000, Fibonacci()) if i % 2 ==0]))