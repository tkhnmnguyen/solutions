def substring(s, index):
    return s[:index]

def check(s, b):
    slen, s = len(s), list(s)
    for i in range(len(b)):
        spos = i % slen
        if b[i] == s[spos]:
            continue
        elif b[i] != s[spos] and b[i] == "?":
            continue
        elif b[i] != s[spos] and s[spos] == "?":
            s[spos] = b[i]
        elif b[i] != s[spos] and s[spos] != "?":
            return False
    return True

with open("Day 4 Puzzle Input.txt") as f:
    barcode = f.read().splitlines()
    counter = 0
    for b in barcode:
        for j in range(1, len(b) + 1):
            substr = substring(b, j )
            if check(substr, b):
                counter += len(substr)
                break

print(counter)

def part2():
    with open("Day 4 Puzzle Input.txt") as fp:
        barcodes = fp.read().splitlines()
        code = "".join(barcodes)
        count = 0
        for j in range(1, len(code) + 1):
            stri = substring(code, j)
            if check(stri, code):
                count += len(stri)
                break
    return count
print(part2())
