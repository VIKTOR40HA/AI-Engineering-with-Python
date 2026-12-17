def math_operations(*args, **kwargs):
    operations = ["a", "s", "d", "m"]

    for index, number in enumerate(args):
        key = operations[index % 4]

        if key == "a":
            kwargs[key] += number

        elif key == "s":
            kwargs[key] -= number

        elif key == "d":
            if number != 0:
                kwargs[key] /= number

        elif key == "m":
            kwargs[key] *= number

    sorted_values = sorted(
        kwargs.items(),
        key=lambda x: (-x[1], x[0])
    )

    result = []

    for key, value in sorted_values:
        result.append(f"{key}: {value:.1f}")

    return "\n".join(result)