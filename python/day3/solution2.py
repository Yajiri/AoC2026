from pathlib import Path


def create_grid(file):
    with open(file, "r") as f:
        grid = [line.strip() for line in f]

    return grid


def find_rotated_squares(file):
    grid = create_grid(file)
    rows = len(grid)
    cols = len(grid[0])
    squares = 0

    points = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                points.append((r, c))

    found = set()

    for r1, c1 in points:
        for r2, c2 in points:
            if (r1, c1) == (r2, c2):
                continue

            dr = r2 - r1
            dc = c2 - c1

            r3 = r1 - dc
            c3 = c1 + dr

            r4 = r2 - dc
            c4 = c2 + dr

            if 0 <= r3 < rows and 0 <= c3 < cols and 0 <= r4 < rows and 0 <= c4 < cols:
                if grid[r3][c3] == "#" and grid[r4][c4] == "#":
                    square = frozenset([(r1, c1), (r2, c2), (r3, c3), (r4, c4)])

                    found.add(square)

    squares = len(found)

    return squares


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input3.txt"
    print(find_rotated_squares(file))
