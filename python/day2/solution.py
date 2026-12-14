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


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input2.txt"
    print(read_file(file))
    print("The list is:", len(read_file(file)), "characters long!")
    print(find_next(file))
