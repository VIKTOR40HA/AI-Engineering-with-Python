import re

trials = int(input())

pattern = r"^(.+?)>([0-9]{3})\|([a-z]{3})\|([A-Z]{3})\|([^<>]{3})<\1$"

for _ in range(trials):
    password = input()

    match = re.match(pattern, password)

    if match:
        encrypted_password = "".join(match.groups()[1:])

        print(f"Password: {encrypted_password}")
    else:
        print("Try another password!")
