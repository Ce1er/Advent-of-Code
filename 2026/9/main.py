import pprint
import itertools as it

TILE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}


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


# TODO: Use Node here and elsewhere as much as possible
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


def replace_dot(lines, y, x):
    if lines[y][x] != ".":
        raise Exception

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
        if not node.mutable:
            forced_tile_directions["right"] = node.left

    new = get_tile(forced_tile_directions)
    if new == ".":
        new = get_tile(tile_directions)
    return new


def get_tiles(left, right, up, down):
    tile_directions = {
        "up": up.down,
        "down": down.up,
        "left": left.right,
        "right": right.left,
    }

    directions = [k for k, v in tile_directions.items() if v]
    for c in it.permutations(directions, 2):
        d = {"up": False, "down": False, "left": False, "right": False}
        for v in c:
            d[v] = True
        yield get_tile(d)


class Lines:
    def __init__(self, lines) -> None:
        self.lines = lines
        print(lines)

    @staticmethod
    def get_print_time(tile: str, x: int, y: int):
        return TILE_TIMES[tile] * (1 + y + 1000 * x)

    def get_total_time(self):
        total = 0
        for y, line in enumerate(self.lines):
            for x, char in enumerate(line):
                total += self.get_print_time(char, x, y)
        return total

    def task_one(self):
        changed = True
        while changed:
            changed = False
            new_lines = self.lines.copy()
            for y, line in enumerate(self.lines):
                for x, char in enumerate(line):
                    if char != ".":
                        continue

                    new = replace_dot(self.lines, y, x)
                    if new != ".":
                        changed = True
                        new_lines[y][x] = new

            self.lines = new_lines.copy()

    def num_dots(self):
        num_dots = 0
        for line in self.lines:
            for char in line:
                if char == ".":
                    num_dots += 1
        return num_dots

    def task_two(self):
        self.task_one()

        found = False
        coords = [-1, -1]
        for y, line in enumerate(self.lines):
            if found:
                break

            for x, char in enumerate(line):
                if char == ".":
                    coords = [y, x]
                    found = True
                    break

        # TODO: Check for "loops". The circuit must be fully connected.
        if not found:
            # We done
            print("DONE")
            print(self.num_dots())
            return 1

        if coords[0] > 0:
            up = Node(self.lines[coords[0] - 1][coords[1]])
        else:
            up = Node("#")

        if coords[0] < len(self.lines) - 1:
            down = Node(self.lines[coords[0] + 1][coords[1]])
        else:
            down = Node("#")

        if coords[1] > 0:
            left = Node(self.lines[coords[0]][coords[1] - 1])
        else:
            left = Node("#")

        if coords[1] < len(self.lines) - 1:
            right = Node(self.lines[coords[0]][coords[1] + 1])
        else:
            right = Node("#")

        for tile in get_tiles(left, right, up, down):
            print(
                "Trying ",
                coords,
                tile,
                "(was " + self.lines[coords[0]][coords[1]] + ")",
            )
            print("Was:", self.num_dots(), self.lines[coords[0]][coords[1]])
            self.lines[coords[0]][coords[1]] = tile
            print("Is:", self.num_dots(), self.lines[coords[0]][coords[1]])
            code = self.task_two()
            print("After:", self.num_dots(), self.lines[coords[0]][coords[1]])
            if code == 0:
                self.lines[coords[0]][coords[1]] = "."
            else:
                return 1

        return 0

    def __str__(self) -> str:
        out = ""
        for line in self.lines:
            out += "".join(line)
            out += "\n"
        return out.strip()


def main():
    with open("input", "r") as f:
        lines = [list(x.strip()) for x in f]

    sol = Lines(lines)
    sol.task_one()
    print(sol.get_total_time())

    code = sol.task_two()
    assert code == 1
    # print(sol.lines)
    print(sol.get_total_time())
    print(sol)


if __name__ == "__main__":
    main()
