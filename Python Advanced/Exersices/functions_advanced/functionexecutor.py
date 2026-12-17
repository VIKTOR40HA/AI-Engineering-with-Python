def func_executor(*args):
    result = []

    for function, arguments in args:
        current_result = function(*arguments)
        result.append(f"{function.__name__} - {current_result}")

    return "\n".join(result)