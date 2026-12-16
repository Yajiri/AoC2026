from pathlib import Path
from collections import deque
import re


MAX_VAL = 9999  # 4-digit screen max


def read_commands(file):
    commands = []
    with open(file, "r") as f:
        for line in f:
            commands.extend(re.findall(r"\[([^\]]+)\]", line))
    return commands


def apply_command(value, command):
    # This checks if the command is valid or if it makes the new_value exeed 3 digits long.
    s = str(value)

    if command.isdigit():
        # [A]: append digits, but if the current value is 0, replace with A
        if value == 0:
            new_value = int(command)
        else:
            # concatenate as strings
            new_value = int(s + command)

    elif command.startswith("*"):
        factor = int(command[1:])
        new_value = value * factor

    elif command.startswith("/"):
        divisor = int(command[1:])
        # integer division, always defined since divisor is positive
        new_value = value // divisor

    elif command == "oct":
        # octal representation of the decimal number, digits interpreted as decimal
        new_value = int(oct(value)[2:])

    elif command == "bksp":
        # remove rightmost digit; if only one digit, value becomes 0
        if len(s) == 1:
            new_value = 0
        else:
            new_value = int(s[:-1])

    elif "->" in command:
        old, new = command.split("->")
        # replace all instances of substring old with new in the decimal representation
        new_s = s.replace(old, new)
        # handle edge-case "empty" -> should not happen for valid input, but be safe
        new_value = int(new_s) if new_s else 0

    else:
        raise ValueError(f"Unknown command: {command}")

    # Safety feature: if result would exceed 4 digits, button does nothing
    if new_value > MAX_VAL:
        return value

    return new_value


def find_all_reachable_numbers(file):
    commands = read_commands(file)

    # BFS/graph exploration over values
    start = 0
    seen = set([start])
    queue = deque([start])

    while queue:
        cur = queue.popleft()

        for cmd in commands:
            nxt = apply_command(cur, cmd)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)

    return seen


def sum_numbers(file):
    reachable = find_all_reachable_numbers(file)
    return sum(reachable)


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input5.txt"
    print(read_commands(file))
    reachable = find_all_reachable_numbers(file)
    print(reachable)
    print(sum_numbers(file))
