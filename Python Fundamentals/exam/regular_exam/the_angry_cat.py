
price_ratings = list(map(int, input().split(", ")))
entry_point = int(input())
item_type = input()

entry_value = price_ratings[entry_point]

left_sum = 0
right_sum = 0

for i in range(entry_point):
    if item_type == "cheap":
        if price_ratings[i] < entry_value:
            left_sum += price_ratings[i]

    elif item_type == "expensive":
        if price_ratings[i] >= entry_value:
            left_sum += price_ratings[i]

for i in range(entry_point + 1, len(price_ratings)):
    if item_type == "cheap":
        if price_ratings[i] < entry_value:
            right_sum += price_ratings[i]

    elif item_type == "expensive":
        if price_ratings[i] >= entry_value:
            right_sum += price_ratings[i]


if left_sum >= right_sum:
    print(f"Left - {left_sum}")
else:
    print(f"Right - {right_sum}")
