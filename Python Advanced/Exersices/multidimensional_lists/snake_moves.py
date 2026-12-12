rows, cols = map(int, input().split())
snake = input()

matrix = []
index = 0

for row in range(rows):
    current_row = []

    for col in range(cols):
        current_row.append(snake[index % len(snake)])
        index += 1

    if row % 2 != 0:
        current_row.reverse()

    matrix.append(current_row)

for row in matrix:
    print("".join(row))