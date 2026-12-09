import pprint
import itertools as it

# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print.

# The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board, and it goes up by 1000 for each tile between this tile and the left edge of the board.
# Could enum dis or use Node more

# TODO: Get all this info and functions and stuff in one place
# Just generally clean up solution
TILE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}


def get_print_time(tile: str, x: int, y: int):
    return TILE_TIMES[tile] * (1 + y + 1000 * x)


def get_total_time(lines: list[str]):
    total = 0
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            total += get_print_time(char, x, y)
    return total


# Node class worth considering
# Think about a better data structure for this
# Could have Nodes linked together
# Those nodes will have 2 or 0 connection points

# Yk what i don't think I want to do a connected Node solution


class Node:
    def __init__(self, tile: str) -> None:
        self.up = False
        self.down = False
        self.left = False
        self.right = False
        self.mutable = False

        match tile:
            case "|":
                self.up = True
                self.down = True
            case "-":
                self.left = True
                self.right = True
            case "F":
                self.down = True
                self.right = True
            case "7":
                self.down = True
                self.left = True
            case "L":
                self.up = True
                self.right = True
            case "J":
                self.up = True
                self.left = True
            case "#":
                pass
            case ".":
                self.mutable = True
                self.up = True
                self.down = True
                self.right = True
                self.left = True
            case _:
                raise ValueError("Invalid tile: " + tile)


def get_tile(tile_directions: dict[str, bool]):
    if list(tile_directions.values()).count(True) != 2:
        return "."

    if tile_directions["left"] and tile_directions["right"]:
        return "-"
    if tile_directions["up"] and tile_directions["down"]:
        return "|"
    if tile_directions["right"] and tile_directions["down"]:
        return "F"
    if tile_directions["left"] and tile_directions["down"]:
        return "7"
    if tile_directions["up"] and tile_directions["right"]:
        return "L"
    if tile_directions["up"] and tile_directions["left"]:
        return "J"

    raise Exception


def get_tiles(tile_directions: dict[str, bool]):
    tiles = []
    if tile_directions["left"] and tile_directions["right"]:
        tiles.append("-")
    if tile_directions["up"] and tile_directions["down"]:
        tiles.append("|")
    if tile_directions["right"] and tile_directions["down"]:
        tiles.append("F")
    if tile_directions["left"] and tile_directions["down"]:
        tiles.append("7")
    if tile_directions["up"] and tile_directions["right"]:
        tiles.append("L")
    if tile_directions["up"] and tile_directions["left"]:
        tiles.append("J")
    return tiles


def get_tile2(up: Node, down: Node, right: Node, left: Node):
    pass


def get_directions(lines, y, x):
    tile_directions = {"up": True, "down": True, "left": True, "right": True}
    forced_tile_directions = {"up": False, "down": False, "left": False, "right": False}
    if y == 0:
        tile_directions["up"] = False
    else:
        node = Node(lines[y - 1][x])
        tile_directions["up"] = node.down
        if not node.mutable:
            forced_tile_directions["up"] = node.down

    if y == len(lines) - 1:
        tile_directions["down"] = False
    else:
        node = Node(lines[y + 1][x])
        tile_directions["down"] = node.up
        if not node.mutable:
            forced_tile_directions["down"] = node.up

    if x == 0:
        tile_directions["left"] = False
    else:
        node = Node(lines[y][x - 1])
        tile_directions["left"] = node.right
        if not node.mutable:
            forced_tile_directions["left"] = node.right

    if x == len(lines[y]) - 1:
        tile_directions["right"] = False
    else:
        node = Node(lines[y][x + 1])
        tile_directions["right"] = node.left
        # print(lines[y][x + 1], node.left, node.mutable)
        if not node.mutable:
            forced_tile_directions["right"] = node.left

    if True in forced_tile_directions.values():
        return forced_tile_directions
    else:
        return tile_directions


def task_one(lines: list[list[str]]):
    # Find tiles which must be a certain value
    # Tiles in a corner
    # Tiles between two connectors

    directions = {"up": True, "down": True, "left": True, "right": True}
    forced_directions = {"up": False, "down": False, "left": False, "right": False}
    changed = True
    while changed:
        changed = False
        new_lines = lines.copy()
        for y, line in enumerate(lines):
            for x, char in enumerate(line):
                if char != ".":
                    continue

                tile_directions = directions.copy()
                forced_tile_directions = forced_directions.copy()

                if y == 0:
                    tile_directions["up"] = False
                else:
                    node = Node(lines[y - 1][x])
                    tile_directions["up"] = node.down
                    if not node.mutable:
                        forced_tile_directions["up"] = node.down

                if y == len(lines) - 1:
                    tile_directions["down"] = False
                else:
                    node = Node(lines[y + 1][x])
                    tile_directions["down"] = node.up
                    if not node.mutable:
                        forced_tile_directions["down"] = node.up

                if x == 0:
                    tile_directions["left"] = False
                else:
                    node = Node(lines[y][x - 1])
                    tile_directions["left"] = node.right
                    if not node.mutable:
                        forced_tile_directions["left"] = node.right

                if x == len(line) - 1:
                    tile_directions["right"] = False
                else:
                    node = Node(lines[y][x + 1])
                    tile_directions["right"] = node.left
                    print(lines[y][x + 1], node.left, node.mutable)
                    if not node.mutable:
                        forced_tile_directions["right"] = node.left

                # TODO: This mostly works but the mutability of the adjacent node matters
                # This doesn't work for connecting two nodes together e.g. F.J to F-J

                if x == 1 and y == 0:
                    print(y, x, tile_directions, forced_tile_directions)
                new = get_tile(forced_tile_directions)
                if new == ".":
                    new = get_tile(tile_directions)
                # print(x, y, tile_directions, new)
                if new != ".":
                    changed = True
                    print()
                    print(y, x, new)
                    print(tile_directions)
                    new_lines[y][x] = new

        # if lines == new_lines:
        #     break
        #
        lines = new_lines.copy()
    return lines


# Something vaguely like this
# This would run into recursion depth problems since there
# are over 1000 dots but I could just increase that.
# It is kinda a DFS so could find another way
# If I can work out better ones to try first that would be cool
# Like check how many valid symbols and start with the ones that don't have many
def task_two(lines: list[list[str]]):
    # if not "." in list(it.chain.from_iterable(lines)):
    #     return lines

    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char != ".":
                continue

            for tile in get_tiles():
                new = lines.copy()

                out = task_two(new)
                if out is not None:
                    return out

    return lines


def main():
    with open("input", "r") as f:
        lines = [list(x.strip()) for x in f]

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

    # pprint.pprint(task_one(lines))

    dots = 0
    new = []
    for line in task_one(lines):
        dots += line.count(".")
        # print("".join(line))
        new.append("".join(line))
    print(get_total_time(new))
    print(dots)

    # Some kind of recursive backtracking could work for task 2
    # Task 2 can just take task 1 as input

    # pprint.pprint(
    #     task_one(
    #         [
    #             ["F", ".", "7", "#", "F", "7"],
    #             ["L", ".", ".", ".", ".", "."],
    #             ["F", ".", ".", "J", "F", "."],
    #             ["L", ".", ".", "7", ".", "."],
    #             ["F", ".", ".", ".", ".", "."],
    #             ["L", ".", "J", "#", "L", "J"],
    #         ]
    #     )
    # )


if __name__ == "__main__":
    main()
