from collections import deque

green_light = int(input())
free_window = int(input())

cars = deque()
total_cars = 0

while True:
    command = input()

    if command == "END":
        print("Everyone is safe.")
        print(f"{total_cars} total cars passed the crossroads.")
        break

    if command != "green":
        cars.append(command)
        continue

    current_time = green_light + free_window

    while cars and current_time > 0:
        car = cars.popleft()

        if len(car) <= current_time:
            current_time -= len(car)
            total_cars += 1
        else:
            character_hit = car[current_time]
            print("A crash happened!")
            print(f"{car} was hit at {character_hit}.")
            exit()