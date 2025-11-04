def part_one(name, moves):
    max_name = len(names) - 1
    current = 0

    for move in moves:
        direction, count = move
        if direction == "L":
            # If we go negative, we'll stop at 0
            current = max(0, current - int(count))
        else:
            # If we go too high, we get the last element
            current = min(max_name, current + int(count))
    return names[current]


def part_two(name, moves):

    current = 0
    circle_size = len(names)

    for move in moves:
        direction = move[0]
        count = move[1:]
        if direction == "L":
            # Subtract however many (even if it loops)
            current = current - int(count)
        else:
            # Add however many (even if it loops)
            current = current + int(count)
    # Modulus operator (%) says give me the remainder. So if there are
    # eight items in the circle, and the current count is 38, `38 % 8 = 4`
    return names[current % circle_size]


def part_three(name, moves):
    circle_size = len(names)
    for move in moves:
        direction = move[0]
        count = int(move[1:])

        # Using the same modulus logic as above get the target name
        target = (-count if direction == "L" else count) % circle_size

        # Stash the target in a temp spot and shuffle the names around
        temp = names[target]
        names[target] = names[0]
        names[0] = temp

    # Whoever is on top now
    return names[0]


def read_file(filename):
    with open(filename) as f:
        return f.read().splitlines()


parts = {"p1": part_one, "p2": part_two, "p3": part_three}

for file, func in parts.items():
    lines = read_file("one/data/{}.txt".format(file))
    names = lines[0].split(",")
    # The file has a blank second line, so we just ignore `lines[1]`
    moves = lines[2].split(",")
    print(file, func(names, moves))
