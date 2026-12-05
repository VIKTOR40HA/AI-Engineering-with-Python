size = int(input())
matrix = []
primary_diagonal = 0
for i in range(size):
    matrix.append(list(map(int, input().split())))
    element = matrix[i][i]
    primary_diagonal += int(element)
print(primary_diagonal)

