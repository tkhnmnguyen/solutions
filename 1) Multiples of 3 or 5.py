from sympy.ntheory import primefactors

print(sum([i for i in range(1000) if any(x in primefactors(i) for x in [3, 5])]))
