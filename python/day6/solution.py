from pathlib import Path


def read_file(file):
    lines = []
    with open(file, "r") as f:
        for line in f:
            lines.append(line.strip())
    return lines


def parse_pairs(file):
    mapping = {}
    lines = read_file(file)
    for line in lines:
        left, right = line.split("-", 1)
        key = int(left)
        values = [int(x) for x in right.split(",")]
        mapping[key] = values
    return mapping


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input6.txt"
    print(parse_pairs(file))
