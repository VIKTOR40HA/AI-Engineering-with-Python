rows, cols = map(int, input().split(", "))
total = 0
matrix = []
for i in range(rows):
    matrix.append(list(map(int, input().split(", "))))
    total += sum(matrix[i])
print(total)
print(matrix)
