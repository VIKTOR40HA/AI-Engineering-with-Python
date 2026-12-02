from collections import deque

food = int(input())
orders = deque(map(int, input().split()))
biggest_order = max(orders)

for i in range(len(orders)):
    current_order = orders[0]
    if current_order > food:
        break
    food -= orders.popleft()

print (biggest_order)
if orders:
    print(f"Orders left: ", end="")
    print(*list(orders))
else:
    print("Orders complete")