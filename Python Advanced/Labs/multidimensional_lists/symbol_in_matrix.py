size = int(input())
matrix = []
is_found = False

for i in range(size):
    matrix.append(list(input()))

symbol = input()

for row in range(size):
    for col in range(size):
        if symbol == matrix[row][col]:
            print(f"({row}, {col})")
            is_found = True
            break
    if is_found:
        break

if not is_found:
    print(f"{symbol} does not occur in the matrix")