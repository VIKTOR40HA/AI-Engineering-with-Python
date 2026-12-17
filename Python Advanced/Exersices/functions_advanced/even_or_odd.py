def even_odd(*args):
    command = args[-1]
    if command == "even":
        return [el for el in args[:-1] if el %2 == 0]
    else:
        return [el for el in args[:-1] if el %2 == 1]