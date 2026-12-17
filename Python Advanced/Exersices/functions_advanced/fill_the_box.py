def fill_the_box(height, length, width, *args):
    box_capacity = height * length * width
    cubes_left = 0

    for arg in args:
        if arg == "Finish":
            break

        if box_capacity >= arg:
            box_capacity -= arg
        else:
            cubes_left += arg - box_capacity
            box_capacity = 0

    if box_capacity > 0:
        return f"There is free space in the box. You could put {box_capacity} more cubes."

    return f"No more free space! You have {cubes_left} more cubes."