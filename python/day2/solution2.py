from pathlib import Path


def read_file(file):
    command = []
    with open(file, "r") as f:
        for line in f:
            line = line.strip()
            command.extend(line)

    return command


def find_next(file):
    colours = "roygbv"
    command = read_file(file)
    steps = 0

    current = colours.index("r")

    for i in range(len(command)):
        next_letter = colours.index(command[i])

        movement = (next_letter - current) % len(colours)

        if movement == 0:
            steps += 6

        steps += movement
        current = next_letter

    return steps


def find_max(file):
    colours = "roygbv"
    command = read_file(file)
    steps = 0

    remaining = {colour: command.count(colour) for colour in colours}

    current = colours.index("r")

    while sum(remaining.values()) > 0:
        for distance in range(6, 0, -1):
            next_position = (current + distance) % len(colours)
            next_colour = colours[next_position]

            if remaining[next_colour] > 0:
                steps += distance
                steps += (remaining[next_colour] - 1) * 6

                remaining[next_colour] = 0
                current = next_position
                break

    return steps


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input2.txt"
    print(read_file(file))
    print("The list is:", len(read_file(file)), "characters long!")
    print(find_max(file))
