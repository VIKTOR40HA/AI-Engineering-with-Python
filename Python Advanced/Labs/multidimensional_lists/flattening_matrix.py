rows = int(input())
matrix = []
my_list = []

for _ in range(rows):
    line = [int(el) for el in input().split(", ")]
    my_list.extend(line)

print(my_list)