tank = 0
pumps = int(input())
best_route = 0

for i in range(pumps):
    sequence = list(map(int, input().split()))
    petrol = sequence[0]
    distance = sequence[1]

    tank += petrol - distance

    if tank < 0:
        best_route = i + 1
        tank = 0

print(best_route)