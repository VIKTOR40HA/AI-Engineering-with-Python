rows, cols = map(int, input().split(", "))
matrix = []
for i in range(rows):
    matrix.append(list(map(int, input().split())))

for i in range(cols):
    col_sum = 0
    for j in range(rows):
        col_sum += matrix[j][i]
    print(col_sum)
    