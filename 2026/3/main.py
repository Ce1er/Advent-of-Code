def count_squares() -> int:
    with open("input", "r") as f:
        grid = [list(x.strip()) for x in f]

    max_size = max(len(grid), len(grid[0]))

    squares = 0
    for y, row in enumerate(grid):
        for x, item in enumerate(row):
            for size in range(1, max_size - max(x, y) - 1):
                if (
                    grid[y][x] == "#"
                    and grid[y + size][x] == "#"
                    and grid[y][x + size] == "#"
                    and grid[y + size][x + size] == "#"
                ):
                    squares += 1

    return squares


if __name__ == "__main__":
    print(count_squares())
