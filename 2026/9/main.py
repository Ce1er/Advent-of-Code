import line_profiler
import itertools as it
import sys

sys.setrecursionlimit(100_000)

TILE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}


class Node:
    def __init__(self, tile: str, y=None, x=None) -> None:
        self.up = False
        self.down = False
        self.left = False
        self.right = False
        self.mutable = False
        self.x = x
        self.y = y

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

    def get_coords(self):
        if self.x is None or self.y is None:
            return None

        return (self.y, self.x)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __eq__(self, other):
        return hash(self) == hash(other)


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


@line_profiler.profile
def main():
    with open("input", "r") as f:
        lines = [list(x.strip()) for x in f]

    # sol = Lines(lines)
    # sol.task_one()
    # print(sol.get_total_time())

    # print(sol.other_task_two())
    # print(sol)
    # print(sol.task_two())

    # code = sol.task_two()
    # print(sol)
    # print(sol.get_total_time())
    # assert code == 1
    # # print(sol.lines)
    # print(sol.get_total_time())
    # print(sol, sol.is_connected())

    nodes = {}
    for y in range(len(lines)):
        for x in range(len(lines[0])):
            if nodes.get(y) is None:
                nodes[y] = {}
            nodes[y][x] = Node2(x, y)
    for y in range(len(lines)):
        for x in range(len(lines[0])):
            char = lines[y][x]
            node = nodes[y][x]
            print(char, y, x)
            match char:
                case "|":
                    assert y - 1 >= 0
                    node.up = nodes[y - 1][x]
                    node.down = nodes[y + 1][x]
                case "-":
                    assert x - 1 >= 0
                    node.left = nodes[y][x - 1]
                    node.right = nodes[y][x + 1]
                case "F":
                    node.down = nodes[y + 1][x]
                    node.right = nodes[y][x + 1]
                case "7":
                    assert x - 1 >= 0
                    node.down = nodes[y + 1][x]
                    node.left = nodes[y][x - 1]
                case "L":
                    assert y - 1 >= 0
                    node.up = nodes[y - 1][x]
                    node.right = nodes[y][x + 1]
                case "J":
                    assert x - 1 >= 0
                    assert y - 1 >= 0
                    node.up = nodes[y - 1][x]
                    node.left = nodes[y][x - 1]
                case "#":
                    pass
                case ".":
                    if y > 0:
                        node.up = nodes[y - 1][x]
                    if y + 1 < len(lines):
                        node.down = nodes[y + 1][x]
                    if x + 1 < len(lines):
                        node.right = nodes[y][x + 1]
                    if x > 0:
                        node.left = nodes[y][x - 1]
                case _:
                    raise ValueError("Invalid tile: " + char)

    # print(nodes)
    origin = nodes[0][0]
    print(repr(origin))
    # For some reason node[0][0] is being updated even though it is a .

    # print(repr(nodes[0][0]))
    # for line in lines:
    #     print(line)
    updated = True
    while updated:
        updated = False
        for y in range(len(nodes)):
            for x in range(len(nodes[0])):
                node = nodes[y][x]
                updated = node.update() or updated

    total = 0
    for y in range(len(nodes)):
        print()
        for x in range(len(nodes[0])):
            node = nodes[y][x]
            total += node.get_value()

            tiles = node.get_tiles()
            if len(tiles) == 1:
                print(tiles[0], end="")
            else:
                print(".", end="")

    print()
    print("Part 1:", total)

    dots = set()
    for line in nodes.values():
        for node in line.values():
            if node.is_dot():
                dots.add(node)
    print("ndots:", len(dots))
    ndots = len(dots)

    clusters = []
    while dots != set():
        cluster = {next(iter(dots))}
        new = cluster.copy()
        while new != set():
            to_add = set()
            for node in new:
                for connected in node.get_connections():
                    if connected.is_dot():
                        to_add.add(connected)

            new = to_add - cluster
            cluster |= new
        dots -= cluster
        clusters.append(sorted(cluster, key=lambda x: len(x.get_connections())))

    lengths = [len(c) for c in clusters]
    assert sum(lengths) == ndots

    for cluster in clusters:
        # for cho in solve_cluster(cluster):
        #     print("cho", cho)

        print("SOLVED", solve_cluster(cluster))

    for y in range(len(nodes)):
        print()
        for x in range(len(nodes[0])):
            node = nodes[y][x]
            total += node.get_value()

            tiles = node.get_tiles()
            if len(tiles) == 1:
                print(tiles[0], end="")
            else:
                print(".", end="")

    return

    all_nodes = []
    first = None
    for k, v in nodes.items():
        for k2, v2 in v.items():
            assert v2.x == k2
            assert v2.y == k

            if v2.get_tiles() != ["#"]:
                if first is None:
                    first = v2
                all_nodes.append(v2)


def cluster_is_solved(cluster):
    connected = {cluster[0]}
    searched = set()
    new = connected
    while new != set():
        print(len(cluster), len(new), len(connected), len(searched))
        while new != set():
            to_add = set()
            for node in new:
                for connected_node in node.get_connections():
                    if not is_valid(connected_node):
                        return False
                    to_add.add(connected_node)

            new = to_add - searched
            searched |= new

    return set(cluster) - connected == set()


def is_valid(node):
    tiles = node.get_tiles()
    return len(tiles) == 1 and "#" not in tiles


def solve_cluster(cluster):
    index = next((i for i, n in enumerate(cluster) if len(n.get_tiles()) != 1), None)

    if index is None:
        return cluster_is_solved(cluster)

    node = cluster[index]
    for c in it.combinations(node.get_directions(), 2):
        print(node.get_coords(), c)
        directions = {"left": False, "right": False, "up": False, "down": False}
        for d in c:
            directions[d] = True

        node.backup()
        node.filter_connections(directions)
        tiles = node.get_tiles()

        if "#" not in tiles and len(tiles) > 0:
            if solve_cluster(cluster):
                return True
        node.restore()
    return False


class Node2:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.left = None
        self.right = None
        self.up = None
        self.down = None
        self.backup_connections = []

    def backup(self):
        self.backup_connections.append(
            {
                "up": self.up,
                "down": self.down,
                "right": self.right,
                "left": self.left,
            }
        )

    def has_backup(self):
        return self.backup_connections is not None

    def restore(self):
        self.set_connections(self.backup_connections.pop())

    def is_dot(self):
        return len(self.get_tiles()) > 1

    def get_connections(self):
        return [v for v in [self.left, self.right, self.up, self.down] if v is not None]

    def set_connections(self, directions):
        self.up = directions["up"]
        self.down = directions["down"]
        self.right = directions["right"]
        self.left = directions["left"]

    def filter_connections(self, directions):
        if not directions["up"]:
            self.up = None
        if not directions["right"]:
            self.right = None
        if not directions["left"]:
            self.left = None
        if not directions["down"]:
            self.down = None

    def get_directions(self):
        return {
            "up": self.up is not None and self.up.down is self,
            "down": self.down is not None and self.down.up is self,
            "left": self.left is not None and self.left.right is self,
            "right": self.right is not None and self.right.left is self,
        }

    def get_required_directions(self):
        directions = {"up": False, "down": False, "right": False, "left": False}
        if self.up is not None:
            directions["up"] = self.up.in_circuit() and self.up.down is self
        if self.down is not None:
            directions["down"] = self.down.in_circuit() and self.down.up is self
        if self.right is not None:
            directions["right"] = self.right.in_circuit() and self.right.left is self
        if self.left is not None:
            directions["left"] = self.left.in_circuit() and self.left.right is self
        return directions

    @line_profiler.profile
    def get_tiles(self):
        out = set()
        directions = [k for k, v in self.get_directions().items() if v]
        required_directions = [
            k for k, v in self.get_required_directions().items() if v
        ]
        n = len(directions)
        if n == 0:
            return ["#"]
        if len(required_directions) == 2:
            directions = required_directions
        for c in it.permutations(directions, 2):
            d = {"up": False, "down": False, "left": False, "right": False}
            for v in c:
                d[v] = True
            out.add(get_tile(d))
        return list(out)

    def in_circuit(self):
        n = [self.left, self.right, self.up, self.down].count(None)
        return n == 2

    @line_profiler.profile
    def update(self):
        # If tile is knowwn but more than 2 connections still exist
        tiles = self.get_tiles()
        if len(tiles) != 1:
            return False
        tile = tiles[0]
        if tile == "." or tile == "#":
            return False
        elif tile == "F" and (self.up is not None or self.left is not None):
            self.up = None
            self.left = None
            return True
        elif tile == "-" and (self.up is not None or self.down is not None):
            self.up = None
            self.down = None
            return True
        elif tile == "|" and (self.left is not None or self.right is not None):
            self.left = None
            self.right = None
            return True
        elif tile == "J" and (self.right is not None or self.down is not None):
            self.right = None
            self.down = None
            return True
        elif tile == "L" and (self.left is not None or self.down is not None):
            self.left = None
            self.down = None
            return True
        elif tile == "7" and (self.right is not None or self.up is not None):
            self.right = None
            self.up = None
            return True
        return False

    def get_value(self):
        tiles = self.get_tiles()
        if len(tiles) != 1:
            return 0
        else:
            tile = tiles[0]
            return TILE_TIMES[tile] * (1 + self.y + 1000 * self.x)

    def __str__(self) -> str:
        out = ""
        if self.left:
            out += "L"
        if self.right:
            out += "R"
        if self.up:
            out += "U"
        if self.down:
            out += "D"
        return out

    def __repr__(self) -> str:
        return f"Node({self} {"".join(self.get_tiles())} ({self.y},{self.x}))"

    def get_coords(self):
        if self.x is None or self.y is None:
            return None

        return (self.y, self.x)


if __name__ == "__main__":
    main()
