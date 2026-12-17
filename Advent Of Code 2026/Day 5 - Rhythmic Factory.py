# from itertools import product
# from functools import reduce
# permute_list = []
# already = []

def addition(s: int) -> int:
    if s == 0:
        return int("8")
    return int(str(s) + "8")

def additiontwo(s: int) -> int:
    if s == 0:
        return int("9")
    return int(str(s) + "9")

def multiplication(s: int) -> int:
    s = s * 5
    return s

def multiplicationtwo(s: int) -> int:
    s = s * 7
    return s

def division(s: int) -> int:
    s = s // 2
    return s

def replace(s: int) -> int:
    a = list(str(s))
    for j in range(len(a)):
        if a[j] == "1":
            a[j] = "9"
    return int("".join(a))

def replacetwo(s: int) -> int:
    a = list(str(s))
    for j in range(len(a)):
        if a[j] == "0":
            a[j] = "2"
    return int("".join(a))

def octal_format(s: int) -> int:
    return int(oct(s)[2:])

def bksp(s: int) -> int:
    a = list(str(s))
    if len(a) < 2:
        return int("0")
    a.pop(len(a) - 1)
    return int("".join(a))

function_list = [addition, multiplication, division, replace, octal_format, bksp, additiontwo, multiplicationtwo,
                 replacetwo]
#
# def reducefunc(result, current):
#     if len(str(current(result))) < 5:
#         return current(result)
#     return result
#
# for i in range(1, len(function_list) + 1):
#     li = product(function_list, repeat=i)
#     for l in li:
#         permute_list.append(l)
# for permute in permute_list:
#     answer = reduce(reducefunc, permute, 0)
#     already.append(answer)
# print(sum(set(already)))

# a set is a mutable, ordered, non-duplicate collection using {}

# OPTIMISED APPROACH

def func(f, v):
    r = f(v)
    return r if len(str(r)) < 5 else v

seen = {0}
answers = set()
for _ in range(9):
    seen = {func(f, v) for v in seen for f in function_list} # initial value is 0, iterates so each function is applied
    # to 0 as a pipeline (guarantees every number reachable with functions, no need to calculate permutations of
    # functions), set comprehension so all values produced are recorded, values added to answer set to remove duplicate
    # values and sum calculated at the end
    answers |= seen # |= is normally OR operator, but is used in context as union operator to combine

print(sum(answers))

