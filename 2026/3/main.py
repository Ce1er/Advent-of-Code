import itertools as it
import numpy as np


def task_1() -> int:
    with open("input", "r") as f:
        grid = [list(x.strip()) for x in f if x != "\n"]

    max_size = min(len(grid), len(grid[0]))

    squares = 0
    for y, row in enumerate(grid):
        for x, item in enumerate(row):
            for size in range(1, max_size - max(x, y)):
                # Check for square with top-left corner x,y and given size
                if (
                    grid[y][x] == "#"
                    and grid[y + size][x] == "#"
                    and grid[y][x + size] == "#"
                    and grid[y + size][x + size] == "#"
                ):
                    squares += 1

    return squares


def rotate(coords, rotation):
    return np.array(
        [
            coords[0] * np.cos(rotation) - coords[1] * np.sin(rotation),
            coords[0] * np.sin(rotation) + coords[1] * np.cos(rotation),
        ],
        np.int64,
    )


def task_2() -> int:
    with open("input", "r") as f:
        grid = np.array([list(x.strip()) for x in f if x != "\n"])

    # squares = 0
    squares = set()

    for coord1, coord2 in it.combinations(np.argwhere(grid == "#"), 2):
        # if not np.all(coord2 > coord1):
        #     continue

        midpoint = (coord2 + coord1) / 2
        corner = coord2 - midpoint

        num = np.complex128(*corner)
        # print(num)
        corner_3 = np.multiply(num, np.complex128(np.cos(np.pi / 2), np.sin(np.pi / 2)))
        corner_4 = np.multiply(
            num, np.complex128(np.cos(-np.pi / 2), np.sin(-np.pi / 2))
        )

        coord3 = np.array(
            [int(corner_3.real + midpoint[0]), int(corner_3.imag + midpoint[1])]
        )
        coord4 = np.array(
            [int(corner_4.real + midpoint[0]), int(corner_4.imag + midpoint[1])]
        )

        # Need to check because negative indexes won't be out of bounds
        if not (np.all(coord3 >= 0) and np.all(coord4 >= 0)):
            continue

        try:
            if grid[*coord3] == "#" and grid[*coord4] == "#":
                # Make hashable and ignore corner order
                corners = str(
                    sorted([str(x) for x in [coord1, coord2, coord3, coord4]])
                )

                # HACK: Check distances
                if not (
                    np.hypot(*(coord1 - coord3))
                    == np.hypot(*(coord3 - coord2))
                    == np.hypot(*(coord1 - coord4))
                    == np.hypot(*(coord4 - coord2))
                ):
                    continue

                squares.add(corners)

        except IndexError:
            # Corner out of bounds of grid
            pass

    return len(squares)


if __name__ == "__main__":
    print(task_1())
    print(task_2())
