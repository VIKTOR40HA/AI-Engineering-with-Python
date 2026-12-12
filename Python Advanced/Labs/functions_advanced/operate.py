def operate(operator, *args):
    result = args[0]

    for number in args[1:]:
        if operator == "+":
            result += number
        elif operator == "-":
            result -= number
        elif operator == "*":
            result *= number
        elif operator == "/":
            result /= number

    return result