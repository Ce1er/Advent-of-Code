# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print.

# The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board, and it goes up by 1000 for each tile between this tile and the left edge of the board.

TILE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}


def get_print_time(tile: str, x: int, y: int):
    return TILE_TIMES[tile] * (1 + y + 1000 * x)


def get_total_time(lines: list[str]):
    total = 0
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            total += get_print_time(char, x, y)
    return total


def task_one(lines: list[str]):
    changed = True
    while changed:
        pass
        # Find tiles which must be a certain value


def main():
    with open("input", "r") as f:
        lines = [x.strip() for x in f]

    assert get_print_time("J", 2, 25) == 26338
    assert get_total_time(["F-7", "|#|", "L-J"]) == 50104
    assert (
        get_total_time(
            [
                "F7F-.....7",
                "|||F..|L..",
                "..||FJL-..",
                "...LJF-..J",
                "L..7#L..-7",
                "F..JF-.F7|",
                "|F7#L..|||",
                "|||F...JLJ",
                "||||..---7",
                "LJLJL----J",
            ]
        )
        == 1853455
    )

    print(task_one(lines))


if __name__ == "__main__":
    main()
