def grocery_store(**kwargs):
    result = ""

    for key, value in sorted(kwargs.items(), key=lambda x: (-x[1], -len(x[0]), x[0])):
        result += f"{key}: {value}\n"

    return result.strip()