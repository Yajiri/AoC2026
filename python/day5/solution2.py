from pathlib import Path
import re
from itertools import product


def read_file(file):
    lines = []
    with open(file, "r") as f:
        for line in f:
            lines.extend(re.findall(r"\[([^\]]+)\]", line))
    return lines


def find_unique_numbers(file):
    commands = read_file(file)
    unique = set()

    for presses in range(1, 5):
        for combination in product(commands, repeat=presses):
            number = 0

            for command in combination:
                if command.isdigit():
                    if number is 0:
                        number = int(command)
                    elif len(str(number)) < 3:
                        number = int(str(number) + command)
                    else:
                        continue
                elif command.startswith("*"):
                    if number is not 0:
                        number *= int(command[1:])
                        if number > 9999:
                            number //= int(command[1:])
                elif command.startswith("/"):
                    if number is not 0:
                        number //= int(command[1:])
                elif command == "oct":
                    if number is not 0:
                        number = int(oct(number)[2:])
                elif command == "bksp":
                    if number is not 0:
                        number = int(str(number)[:-1] or "0")
                elif "->" in command:
                    if number is not 0:
                        old, new = command.split("->")
                        number = int(str(number).replace(old, new))

            else:
                if number is not 0:
                    unique.add(number)

    return unique


def sum(file):
    unique = find_unique_numbers(file)
    sum = 0
    for i in unique:
        sum += i
    return sum


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input5.txt"
    print(read_file(file))
    print(find_unique_numbers(file))
    print(sum(file))
