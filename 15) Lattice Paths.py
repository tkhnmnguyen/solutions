# every path totals 40 steps as each path has 20 right moves and 20 down moves
# each sequence of 40 steps is a permutation of 20 rights and downs so the answer
# 40P20

from math import perm
print(perm(40, 20))