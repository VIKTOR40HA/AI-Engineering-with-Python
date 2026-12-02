from collections import deque

stack = deque()

sequence = input()

for char in sequence:
    if char in "({[":
        stack.append(char)
    else:
        if not stack:
            print("NO")
            break

        last = stack.pop()

        if (char == ")" and last != "(") or \
           (char == "]" and last != "[") or \
           (char == "}" and last != "{"):
            print("NO")
            break
else:
    if not stack:
        print("YES")
    else:
        print("NO")