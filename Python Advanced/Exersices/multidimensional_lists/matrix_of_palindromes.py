rows, cols = map(int, input().split())

matrix = []

for row in range(rows):
    current_row = []
    for col in range(cols):
        first_last = chr(97 + row)
        middle = chr(97 + row + col)
        current_row.append(first_last + middle + first_last)
    matrix.append(current_row)

for row in matrix:
    print(*row)