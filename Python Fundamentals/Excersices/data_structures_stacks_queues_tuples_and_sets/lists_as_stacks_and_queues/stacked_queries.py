from hmac import new

stack = []
n = int(input())

for i in range(n):
    current_query = input().split()
    command = current_query[0]
    if command == "1":
        stack.append(int(current_query[1]))
    elif command == "2":
        if(len(stack) > 0):
            stack.pop()
    elif command == "3":
        if (len(stack) > 0):
            print(max(stack))
    else:
        if (len(stack) > 0):
            print(min(stack))

reversed_stack = reversed(stack)

print(*list(reversed_stack), sep=", ")