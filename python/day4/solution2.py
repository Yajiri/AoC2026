from pathlib import Path


def read_file(file):
    lines = []
    with open(file, "r") as f:
        for line in f:
            line = line.strip()
            lines.append(line)
    return lines


def one_line(file):
    lines = ["".join(read_file(file))]
    input_count = 0

    for line in lines:
        for chunk_size in range(1, len(line) + 1):
            pattern = {}

            valid = True

            for i, char in enumerate(line):
                if char == "?":
                    continue

                pos = i % chunk_size

                if pos in pattern and pattern[pos] != char:
                    valid = False
                    break

                pattern[pos] = char

            if valid:
                input_count += chunk_size
                break

    return input_count


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input4.txt"
    print(one_line(file))
