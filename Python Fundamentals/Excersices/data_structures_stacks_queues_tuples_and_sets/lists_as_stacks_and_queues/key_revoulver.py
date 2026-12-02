bullet_price = int(input())
barrel_size = int(input())

bullets = list(map(int, input().split()))
locks = list(map(int, input().split()))

intelligence_value = int(input())

bullets_fired = 0

while bullets and locks:

    bullet = bullets.pop()
    lock = locks[0]

    if bullet <= lock:
        print("Bang!")
        locks.pop(0)
    else:
        print("Ping!")

    bullets_fired += 1

    if bullets and bullets_fired % barrel_size == 0:
        print("Reloading!")

if not locks:
    bullets_left = len(bullets)
    money_earned = intelligence_value - bullets_fired * bullet_price

    print(f"{bullets_left} bullets left. Earned ${money_earned}")
else:
    print(f"Couldn't get through. Locks left: {len(locks)}")