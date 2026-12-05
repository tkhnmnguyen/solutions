from collections import Counter
from math import prod

with open("Day 1 Puzzle Input.txt") as f:
    raw = f.read().splitlines()
    arr = [int(x) for x in raw]
    # list comprehension gets each element of string as a list element and converts to int
    com = Counter(arr).most_common(3)
    # uses Counter library to find three most common numbers which returns as 2D array in form [(num, freq)...]
    num = [x[0] for x in com]
    # finds number
    print(prod(num))
    # uses product function of math module
    le_com = dict(Counter(arr)) # unpacks Counter object into dictionary
    le_com_arr = [[key, value] for key, value in le_com.items()]
    sort_arr = sorted(le_com_arr, key=lambda x: x[1])[:3] # sorted() sorts an iterable
    prod_sort_arr = prod([x[0] for x in sort_arr])
    print(prod_sort_arr)
