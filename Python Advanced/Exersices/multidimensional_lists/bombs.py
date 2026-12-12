size = int(input())

matrix = []

for _ in range(size):
    matrix.append(list(map(int, input().split())))

bombs = input().split()

directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
]

for bomb in bombs:
    row, col = map(int, bomb.split(","))

    if matrix[row][col] <= 0:
        continue

    damage = matrix[row][col]

    for r, c in directions:
        new_row = row + r
        new_col = col + c

        if (0 <= new_row < size
                and 0 <= new_col < size
                and matrix[new_row][new_col] > 0):

            matrix[new_row][new_col] -= damage

    matrix[row][col] = 0

alive_cells = 0
sum_cells = 0

for row in matrix:
    for element in row:
        if element > 0:
            alive_cells += 1
            sum_cells += element

print(f"Alive cells: {alive_cells}")
print(f"Sum: {sum_cells}")

for row in matrix:
    print(*row)