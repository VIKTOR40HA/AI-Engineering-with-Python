
from collections import deque

clothes = deque(map(int, input().split()))
capacity = int(input())

needed_racks = 1
current_load = 0

while clothes:
    current_cloth = clothes[-1]

    if current_load + current_cloth <= capacity:
        current_load += clothes.pop()
    else:
        needed_racks += 1
        current_load = 0

print(needed_racks)
