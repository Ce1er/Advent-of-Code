import itertools as it


class Node:
    def __init__(self, label) -> None:
        self.connections: set[Node] = set()
        self.label = label

    def connect(self, node):
        if node in self.connections:
            return

        self.connections.add(node)
        node.connect(self)

    def get_connections(self):
        return self.connections

    def is_corner(self):
        return len(self.connections) == 2

    def is_edge(self):
        return len(self.connections) == 3

    def __repr__(self):
        return "Node: " + self.label


def create_nodes() -> set[Node]:
    nodes: dict[str, Node] = {}
    with open("input", "r") as f:
        for line in f:
            frm, to = line.split("-")
            if nodes.get(frm) is None:
                nodes[frm] = Node(frm)

            for n in to.strip().split(","):
                if nodes.get(n) is None:
                    nodes[n] = Node(n)

                nodes[frm].connect(nodes[n])

    return set(nodes.values())


def task_one() -> int:
    nodes = create_nodes()
    corners = set(filter(lambda x: x.is_corner(), nodes))
    edges = set(filter(lambda x: x.is_edge(), nodes))
    distance = len(edges) // 4

    # The middle will be the only one within `distance` of all corners.
    middle = set(nodes)
    for corner in corners:
        searched: set[Node] = set()
        new = {corner}
        for i in range(distance + 1):
            found = set()
            for node in new:
                found |= node.get_connections()

            new = found - searched
            searched |= found

        middle &= searched

    assert len(middle) == 1

    return next(iter(middle)).label


def distance(node1: Node, node2: str) -> int:
    found = {node1}
    new = found.copy()
    distance = 0
    while True:
        distance += 1
        to_search = new.copy()
        new = set()
        for node in to_search:
            new |= node.get_connections()

        for node in new:
            if node.label == node2:
                return distance
        found |= new


def get_coordinates(target: str, corners: list[list[Node]], side_length: int):
    # Corners should be [[TL, BR], [BL, TR]]
    x = corners[0][0]
    edge_nodes: list[Node] = [x]
    while len(edge_nodes) != side_length:
        for node in x.get_connections():
            if node in edge_nodes:
                continue

            if node.is_edge() or node.is_corner():
                x = node
                edge_nodes.append(node)
                break

    other_corner = edge_nodes[-1]
    # if len(other_corner) == 0:
    #     raise Exception

    # I think how I was doing it before might be nicer if it actually worked
    if other_corner == corners[1][0]:
        # BL
        # 1. Find nodes with y coordinate around the target. Above and below it shouldn't be in distance. If it is only in distance at the correct y coordinate then we can determine the exact coordinate.
        distances = []
        for n in edge_nodes:
            distances.append(distance(n, target))

        lowest = min(distances)
        return (distances.index(lowest), lowest)
    elif other_corner == corners[1][1]:
        # TR
        # 1. Find nodes with x coordinate around the target
        distances = []
        for n in edge_nodes:
            distances.append(distance(n, target))
        lowest = min(distances)
        return (lowest, distances.index(lowest))
    else:
        raise Exception


# Corners should be [[TL, BR], [BL, TR]]
def rotate_corners(corners):
    return [[corners[1][0], corners[1][1]], [corners[0][1], corners[0][0]]]


def flip_corners(corners):
    return [[corners[1][1], corners[1][0]], [corners[0][1], corners[0][0]]]


def task_two() -> str:
    nodes = create_nodes()
    corners = set(filter(lambda x: x.is_corner(), nodes))
    edges = set(filter(lambda x: x.is_edge(), nodes))
    side_length = (len(edges) // 4) + 2

    opposite_corners: list[list[Node]] = []

    first_corner = next(iter(corners))
    found = {first_corner}
    new = found.copy()
    while len(corners & found) == 1:
        to_search = new.copy()
        new = set()
        for node in to_search:
            new |= node.get_connections()

        found |= new

    opposite_corners.append([first_corner, next(iter(corners - found))])
    opposite_corners.append(list(corners - set(opposite_corners[0])))

    scales: set[float] = set()
    # FIXME: The flipping corner logic is off
    # I should probably just make some flip and rotate methods

    for r1 in (False, True):
        c = opposite_corners
        if r1:
            c = flip_corners(c)

        for reverse in (False, True):
            if reverse:
                c = rotate_corners(c)
            pair1 = list(c[0])
            pair2 = list(c[1])

            one_coords = get_coordinates("1", [pair1, pair2], side_length)
            two_coords = get_coordinates("2", [pair1, pair2], side_length)
            three_coords = get_coordinates("3", [pair1, pair2], side_length)
            ans_coords = get_coordinates("2026", [pair1, pair2], side_length)

            x, y = one_coords[0] - 47, one_coords[1] - 30
            if (
                (two_coords[0] - x == 29)
                and (two_coords[1] - y == 59)
                and (three_coords[0] - x == 56)
                and (three_coords[1] - y == 35)
            ):
                return f"{ans_coords[0]-x},{ans_coords[1]-y}"

    # x, y = ans_coords[0] - one_coords[0], ans_coords[1] - one_coords[1]
    # for other in (two_coords, three_coords):
    #     if not (
    #         (ans_coords[0] - other[0] == x) and (ans_coords[1] - other[1] == y)
    #     ):
    #         break
    # else:
    #     print("ANSWER", ans_coords)

    print("SCALES", scales)

    print(len(edges), len(corners), len(nodes))
    for node in nodes - edges - corners:
        if len(node.get_connections()) != 4:
            raise Exception

    return "hi"
    # Try every corner as 0,0
    # We can determine the coordinates of a node based on its position from the corners


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

# Could do it based on distance from sides.
# Need to determine which corners are diagonal from each other

if __name__ == "__main__":
    # print(task_one())
    print(task_two())
