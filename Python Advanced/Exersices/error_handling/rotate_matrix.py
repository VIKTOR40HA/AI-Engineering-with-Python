class MatrixContentError(Exception):
    pass


class MatrixSizeError(Exception):
    pass


def rotate_matrix(matrix):
    return [list(row) for row in zip(*matrix[::-1])]


matrix = []

while True:
    line = input()

    if line == "":
        break

    try:
        matrix.append(list(map(int, line.split())))
    except ValueError:
        raise MatrixContentError(
            "The matrix must consist of only integers"
        )

if not matrix or any(len(row) != len(matrix) for row in matrix):
    raise MatrixSizeError(
        "The size of the matrix is not a perfect square"
    )

rotated_matrix = rotate_matrix(matrix)

for row in rotated_matrix:
    print(*row)