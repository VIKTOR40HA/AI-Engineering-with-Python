def negative_sum(*args):
    result = 0
    for arg in args:
        if arg < 0:
            result += arg
    return abs(result)


def positive_sum(*args):
    result = 0
    for arg in args:
        if arg > 0:
            result += arg
    return result


numbers = list(map(int, input().split()))

negatives = negative_sum(*numbers)
positives = positive_sum(*numbers)

print(f"-{negatives}")
print(positives)
if negatives >= positives:
    print("The negatives are stronger than the positives")
elif positives > negatives:
    print("The positives are stronger than the negatives")
