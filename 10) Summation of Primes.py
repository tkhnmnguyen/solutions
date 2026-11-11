from sympy.ntheory.generate import sieve

primes = list(sieve.primerange(1, 2000001))
print(sum(primes))

