from pathlib import Path


def create_grid(file):
    with open(file, "r") as f:
        grid = [line.strip() for line in f]

    return grid


def find_squares(file):
    grid = create_grid(file)
    rows = len(grid)
    cols = len(grid[0])
    squares = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                for i in range(c + 1, cols):
                    if grid[r][i] == "#":
                        distance = i - c

                        if r + distance < rows:
                            if (
                                grid[r + distance][c] == "#"
                                and grid[r + distance][i] == "#"
                            ):
                                squares += 1
    return squares


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input3.txt"
    print(find_squares(file))
