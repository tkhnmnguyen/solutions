with open('numbers.txt', 'r') as numbers:
    a = [num.strip().split() for num in numbers]
    a = [[int(str(i)) for i in j] for j in a]

for row in range(len(a) - 2, -1, -1):
    for col in range(len(a[row])):
        a[row][col] += max(a[row + 1][col], a[row + 1][col + 1])
print(a[0][0])
# starts from the penultimate line and finds the maximum totals of numbers in the current row and next row