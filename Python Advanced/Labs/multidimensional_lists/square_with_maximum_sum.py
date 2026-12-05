rows, cols = map(int, input().split(", "))
matrix = []

for _ in range(rows):
    matrix.append(list(map(int, input().split(", "))))

biggest_square_sum = float("-inf")
best_matrix = []

for row in range(rows - 1):
    for col in range(cols - 1):
        current_sum = (
            matrix[row][col] +
            matrix[row][col + 1] +
            matrix[row + 1][col] +
            matrix[row + 1][col + 1]
        )

        if current_sum > biggest_square_sum:
            biggest_square_sum = current_sum
            best_matrix = [
                [matrix[row][col], matrix[row][col + 1]],
                [matrix[row + 1][col], matrix[row + 1][col + 1]]
            ]

print(*best_matrix[0])
print(*best_matrix[1])
print(biggest_square_sum)