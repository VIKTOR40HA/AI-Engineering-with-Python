from collections import deque

robots_input = input().split(";")

robots = []

for robot in robots_input:
    name, processing_time = robot.split("-")
    robots.append([name, int(processing_time), 0])

start_time = input().split(":")
hours, minutes, seconds = map(int, start_time)

current_time = hours * 3600 + minutes * 60 + seconds

products = deque()

while True:
    product = input()

    if product == "End":
        break

    products.append(product)

while products:
    current_time += 1
    current_product = products.popleft()

    for robot in robots:
        name, processing_time, free_at = robot

        if free_at <= current_time:
            robot[2] = current_time + processing_time

            hours = (current_time // 3600) % 24
            minutes = (current_time // 60) % 60
            seconds = current_time % 60

            print(f"{name} - {current_product} "
                  f"[{hours:02d}:{minutes:02d}:{seconds:02d}]")

            break
    else:
        products.append(current_product)