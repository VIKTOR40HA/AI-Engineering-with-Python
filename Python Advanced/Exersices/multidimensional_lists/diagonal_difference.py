size = int(input())
primary_diagonal = []
secondary_diagonal = []

matrix = [[int(x) for x in input().split()] for _ in range(size)]

primary_sum = sum(matrix[i][i] for i in range(size))
secondary_sum = sum(matrix[i][-1-i] for i in range(size))


print(abs(primary_sum - secondary_sum))

