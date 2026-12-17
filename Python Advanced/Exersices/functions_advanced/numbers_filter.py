def even_odd_filter(**kwargs):
    result = {}

    for key, values in kwargs.items():
        if key == "odd":
            result[key] = [num for num in values if num % 2 != 0]
        elif key == "even":
            result[key] = [num for num in values if num % 2 == 0]

    return dict(sorted(result.items(), key=lambda x: len(x[1]), reverse=True))