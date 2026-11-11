# composite = []
# import sympy as sp
# for i in range(1, 10001):
#     if not sp.isprime(i):
#         composite.append(i)
# print(composite)

# factorint(n) returns dictionary {primefactor:exponent,...}
import sympy as sp
print(sp.ntheory.factor_.primefactors(20))
print(sp.factorint(20))
list1 = [i for i, n in sp.factorint(20).items() for _ in range(n)]
print(list1)

