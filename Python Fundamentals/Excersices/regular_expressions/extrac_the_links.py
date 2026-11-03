import re

pattern = r'www\.[A-Za-z0-9-]+(?:\.[a-z]+)+'

while True:
    try:
        line = input()
    except EOFError:
        break

    matches = re.findall(pattern, line)

    for link in matches:
        print(link)