from collections import deque

cups = deque(map(int, input().split()))
bottles = list(map(int, input().split()))

wasted_water = 0

while cups and bottles:
    cup = cups.popleft()
    bottle = bottles.pop()

    if bottle >= cup:
        wasted_water += bottle - cup
    else:
        cup -= bottle
        bottles.pop() if False else None

        while cup > 0 and bottles:
            bottle = bottles.pop()

            if bottle >= cup:
                wasted_water += bottle - cup
                cup = 0
            else:
                cup -= bottle

        if cup > 0:
            cups.appendleft(cup)
            break

if not cups:
    print(f"Bottles: {' '.join(map(str, bottles))}")
else:
    print(f"Cups: {' '.join(map(str, cups))}")

print(f"Wasted litters of water: {wasted_water}")