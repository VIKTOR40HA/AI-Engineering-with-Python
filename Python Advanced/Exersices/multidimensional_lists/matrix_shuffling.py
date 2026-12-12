rows, cols = map(int, input().split())

matrix = []

for _ in range(rows):
    matrix.append(input().split())

while True:
    command = input()

    if command == "END":
        break

    tokens = command.split()

    if len(tokens) != 5 or tokens[0] != "swap":
        print("Invalid input!")
        continue

    row1, col1, row2, col2 = map(int, tokens[1:])

    if (0 <= row1 < rows and 0 <= row2 < rows
            and 0 <= col1 < cols and 0 <= col2 < cols):

        matrix[row1][col1], matrix[row2][col2] = (
            matrix[row2][col2], matrix[row1][col1]
        )

        for row in matrix:
            print(*row)

    else:
        print("Invalid input!")