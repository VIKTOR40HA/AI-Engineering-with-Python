def age_assignment(*args, **kwargs):
    people = {}

    for name in args:
        people[name] = kwargs[name[0]]

    result = []

    for name, age in sorted(people.items()):
        result.append(f"{name} is {age} years old.")

    return "\n".join(result)