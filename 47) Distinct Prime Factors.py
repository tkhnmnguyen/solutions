from sympy.ntheory import primefactors

def cons_num(num):
    a = primefactors(num) + primefactors(num + 1) + primefactors(num + 2) + primefactors(num + 3)
    if len(a) == 16:
        print(num, "True")
        return True
    print(num, "False")
    return False

class Factor:
    def __init__(self):
        self.start = 645
    def __iter__(self):
        return self
    def __next__(self):
        n = cons_num(self.start)
        self.start += 1
        return n
    __call__ = __next__

for x in iter(Factor(), True):
    print(x)
