rows,cols = map(int,input().split())
matrix = [[i for i in input().split()] for j in range(rows)]
count = 0
positive = True
for row in range(rows-1):
    for col in range(cols-1):
        positive = True
        symbol = matrix[row][col]
        if matrix[row][col+1] != symbol:
            positive = False
        if matrix[row+ 1][col] != symbol:
            positive = False
        if matrix[row +1][col+1] != symbol:
            positive = False
        if positive:
            count += 1

print(count)