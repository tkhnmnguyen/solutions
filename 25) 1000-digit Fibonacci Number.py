from functools import cache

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
        if len(str(n)) == 1000:
            print(self.start)
            return True
        else:
            self.start += 1
            return self.start
    __call__ = __next__

for _ in iter(Fibonacci(), True):
    pass