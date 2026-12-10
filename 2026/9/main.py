import pprint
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

    def is_connected(self):
        # if self.num_dots() != 0:
        #     return False

        print(self)

        start = [0, 0]
        coords = start.copy()
        nodes = set()
        nodes.add(Node(self.lines[coords[0]][coords[1]], coords[0], coords[1]))
        new = nodes.copy()
        while len(new) > 0:
            to_add = set()
            for node in new:
                # print(node.get_coords(), node.left, node.right, node.up, node.down)
                coords = node.get_coords()
                # print(self.lines[coords[0]][coords[1]])
                if node.right:
                    coords = node.get_coords()
                    coords[1] += 1
                    if coords[1] < len(self.lines[0]):
                        tmp = Node(
                            self.lines[coords[0]][coords[1]], coords[0], coords[1]
                        )
                        if tmp.left:
                            to_add.add(tmp)
                        else:
                            return False
                    else:
                        return False
                if node.left:
                    coords = node.get_coords()
                    coords[1] -= 1
                    if coords[1] >= 0:
                        tmp = Node(
                            self.lines[coords[0]][coords[1]], coords[0], coords[1]
                        )
                        if tmp.right:
                            to_add.add(tmp)
                        else:
                            return False
                    else:
                        return False
                if node.up:
                    # print(2)
                    coords = node.get_coords()
                    coords[0] -= 1
                    if coords[0] >= 0:
                        # print(3)
                        tmp = Node(
                            self.lines[coords[0]][coords[1]], coords[0], coords[1]
                        )
                        if tmp.down:
                            # print(4)
                            to_add.add(tmp)
                        else:
                            # print(5)
                            return False
                    else:
                        return False
                if node.down:
                    coords = node.get_coords()
                    coords[0] += 1
                    if coords[0] < len(self.lines):
                        tmp = Node(
                            self.lines[coords[0]][coords[1]], coords[0], coords[1]
                        )
                        if tmp.up:
                            to_add.add(tmp)
                        else:
                            return False
                    else:
                        return False

            new = to_add - nodes
            nodes |= to_add

        print("ASD", self, len(nodes) == len(self.lines) * len(self.lines[0]))
        return len(nodes) == len(self.lines) * len(self.lines[0])

    def task_two(self):
        # self.task_one()
        if self.num_dots() == 0:
            if self.is_connected():
                return 1
            else:
                return 0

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

        print(coords, self.lines[coords[0]][coords[1]])
        print(coords[0] + 1, len(self.lines), coords[0] + 1 < len(self.lines))
        print(self)
        if coords[0] > 0:
            up = Node(self.lines[coords[0] - 1][coords[1]])
        else:
            up = Node("#")

        if coords[0] + 1 < len(self.lines):
            down = Node(self.lines[coords[0] + 1][coords[1]])
        else:
            down = Node("#")

        if coords[1] > 0:
            left = Node(self.lines[coords[0]][coords[1] - 1])
        else:
            left = Node("#")

        if coords[1] + 1 < len(self.lines[0]):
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
                # return 0
                print("Backtrack")
            else:
                return 1

        if not self.is_connected():
            return 0
        else:
            return 1

    # Brute force instead of a proper DFS
    def other_task_two(self):
        print(self)
        dots = []
        for y, line in enumerate(self.lines):
            for x, char in enumerate(line):
                if char == ".":
                    dots.append([y, x])
        if len(dots) == 0:
            return
        coords = dots[0]

        if coords[0] > 0:
            up = Node(self.lines[coords[0] - 1][coords[1]])
        else:
            up = Node("#")

        if coords[0] + 1 < len(self.lines):
            down = Node(self.lines[coords[0] + 1][coords[1]])
        else:
            down = Node("#")

        if coords[1] > 0:
            left = Node(self.lines[coords[0]][coords[1] - 1])
        else:
            left = Node("#")

        if coords[1] + 1 < len(self.lines[0]):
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
            # code = self.task_two()
            print("After:", self.num_dots(), self.lines[coords[0]][coords[1]])

            self.other_task_two()
            if self.is_connected():
                print("good", self)
                return
            self.lines[coords[0]][coords[1]] = "."

    def __str__(self) -> str:
        out = ""
        for line in self.lines:
            out += "".join(line)
            out += "\n"
        return out.strip()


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
    # print(len(all_nodes))
    # all_nodes.append(first)

    # FIXME: Bad route
    # print("Euler", isEulerCircuit(all_nodes, len(nodes), len(nodes[0])))
    # route = isEulerCircuit(all_nodes, len(nodes), len(nodes[0]))
    # for i, node in enumerate(route[1:-1]):
    #     i += 1
    #     next_node = route[i + 1]
    #     previous_node = route[i - 1]
    #     # print(repr(node, next_node, previous_node))
    #
    #     for connected in (next_node, previous_node):
    #         if connected.x == node.x + 1 and connected.y == node.y:
    #             node.right = connected
    #         elif connected.x == node.x - 1 and connected.y == node.y:
    #             node.left = connected
    #         elif connected.y == node.y + 1 and connected.x == node.x:
    #             node.down = connected
    #         elif connected.y == node.y - 1 and connected.x == node.x:
    #             node.up = connected
    #         else:
    #             print(node.get_coords(), connected.get_coords())
    #             raise Exception

    # print(len(route))
    # print(dfsUtil(first,all_nodes,len(nodes)))

    # FIXME: Route doesn't seem to be possible. Maybe some nodes have weird connections.
    # route = dfs(sorted(all_nodes, key=lambda x: len(x.get_tiles())))
    # print(len(route), len(all_nodes))
    # print(repr(route[4:7]))
    # # return
    #
    # for i, node in enumerate(route[1:-1]):
    #     i += 1
    #     # TODO: Make sure node is connected to the node before and after in the route
    #     before = route[i - 1]
    #     after = route[i + 1]
    #     connections = (before, after)
    #
    #     print(repr(node), repr(connections))
    #
    #     directions = {"left": False, "right": False, "up": False, "down": False}
    #     for connection in connections:
    #         assert (
    #             abs(node.x - connection.x) <= 1
    #         ), f"{i}: {repr(node)}, {repr(connection)}"
    #         assert (
    #             abs(node.y - connection.y) <= 1
    #         ), f"{i}: {repr(node)}, {repr(connection)}"
    #         assert abs(node.x - connection.x) + abs(node.y - connection.y) == 1
    #
    #         if connection.x == node.x + 1:
    #             directions["right"] = True
    #         elif connection.x == node.x - 1:
    #             directions["left"] = True
    #         elif connection.y == node.y + 1:
    #             directions["down"] = True
    #         elif connection.y == node.y - 1:
    #             directions["up"] = True
    #
    #     ds = [d for d, v in directions.items() if v]
    #     assert len(ds) == 2
    #
    #     for d in ds:
    #         match d:
    #             case "left":
    #                 node.left = None
    #             case "up":
    #                 node.up = None
    #             case "down":
    #                 node.down = None
    #             case "right":
    #                 node.right = None
    #
    #     total += node.get_value()
    #
    # print("Part 2:", total)


def hash_coords(coords, max_columns):
    return coords[0] * max_columns + coords[1]


def dfsUtil(node, visited, nodes, max_columns, res=None):
    if res is None:
        res = []
    res.append(node)

    visited[hash_coords(node.get_coords(), max_columns)] = True

    for connected in node.get_connections():
        if node not in connected.get_connections():
            continue
        if not visited[hash_coords(connected.get_coords(), max_columns)]:
            res = dfsUtil(connected, visited, nodes, max_columns, res)
    return res


def isConnected(nodes, rows, columns):
    visited = [False] * rows * columns
    # for node in nodes:
    #     visited[hash_coords(node.get_coords(), nodes)] = False

    i = 0
    while i < len(nodes):
        if len(nodes[i].get_connections()) > 0:
            break
        i += 1
    if i == len(nodes):
        return True

    return dfsUtil(nodes[i], visited, nodes, columns)

    # for i, node in enumerate(nodes):
    #     if not visited[i] and len(node.get_connections()) > 0:
    #         return False
    # for node in nodes:
    #     if (
    #         not visited[hash_coords(node.get_coords(), columns)]
    #         and len(node.get_connections()) > 0
    #     ):
    #         return False
    # return True


def isEulerCircuit(nodes, rows, columns):
    # if not isConnected(nodes, rows, columns):
    #     return 0

    return isConnected(nodes, rows, columns)

    odd = 0
    for node in nodes:
        if len(node.get_connections()) % 2 == 1:
            odd += 1

    print(odd)
    return odd == 0


# def dfs(cluster):
#     visited = set()
#     res = []
#     solve_cluster(cluster, visited, cluster[0], res)
#     return res


# TODO: Remove from visited when backtracking
# def solve_cluster(cluster, visited, current_node, res):
#     visited.add(current_node)
#     res.append(current_node)
#     for node in current_node.get_connections():
#         assert abs(node.x - current_node.x) <= 1
#         assert abs(node.y - current_node.y) <= 1
#         assert abs(node.x - current_node.x) + abs(node.y - current_node.y) == 1
#         if node not in visited:
#             if node in cluster:
#                 solve_cluster(cluster, visited, node, res)
#             else:
#                 visited.add(node)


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


# def solve_cluster(cluster, index=None, visited=None, choices=None):
#     if visited is None:
#         visited = [False] * len(cluster)
#     if choices is None:
#         choices = {}
#     if index is None:
#         for i, node in enumerate(cluster):
#             if len(node.get_tiles()) != 1:
#                 index = i
#                 break
#
#     node = cluster[index]
#     visited[index] = True
#
#     for c in it.combinations(node.get_directions(), 2):
#         directions = {"left": False, "right": False, "up": False, "down": False}
#         for d in c:
#             directions[d] = True
#
#         node.backup()
#         node.filter_connections(directions)
#         tiles = node.get_tiles()
#         if not ("#" in tiles or len(tiles) == 0):
#             choices[node.get_coords()] = tiles[0]
#             for i, connected in enumerate(cluster):
#                 if not visited[i] and len(connected.get_tiles()) != 1:
#                     solve_cluster(cluster, i, visited, choices)
#         node.restore()
#
#     return choices

# return choices
# if cluster_is_solved(cluster):
#     return choices
# else:
#     return None

#     for i, connected in enumerate(cluster):
#         if not visited[i]:
#             solve_cluster(cluster, i, visited)
# else:
#     node.restore()

# if not cluster_is_solved(cluster):
#     node.restore()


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
