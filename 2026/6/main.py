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


def get_coordinates(
    target: str, corners: list[list[Node]], side_length: int
) -> tuple[int, int]:
    # Corners should be [{TL, BR}, {BL, TR}]

    distances = {
        "tl": distance(corners[0][0], target),
        "br": distance(corners[0][1], target),
        "bl": distance(corners[1][0], target),
        "tr": distance(corners[1][1], target),
    }

    # x = distances["tr"] - distances["tl"]
    # y = distances["tl"] - distances["bl"]
    midpoint = side_length // 2
    #
    # # FIXME:
    # print(x, y, midpoint)
    # return midpoint + x // 2, midpoint + y // 2

    for x in range(side_length):
        for y in range(side_length):
            if (
                x + y == distances["tl"]
                and x + (side_length - y + 1) == distances["bl"]
                # and (side_length - x + 1) + y == distances["tr"]
                # and x + (side_length - y + 1) == distances["bl"]
                # and (side_length - x) + y == distances["tr"]
            ):
                print(x, y, side_length, "hi")
                print(side_length, x, y, distances["tr"], distances["br"])
                print(distances)


def task_two() -> str:
    nodes = create_nodes()
    corners = set(filter(lambda x: x.is_corner(), nodes))
    edges = set(filter(lambda x: x.is_edge(), nodes))
    side_length = (len(edges) // 4) + 2

    opposite_corners: list[set[Node]] = []

    first_corner = next(iter(corners))
    found = {first_corner}
    new = found.copy()
    while len(corners & found) == 1:
        to_search = new.copy()
        new = set()
        for node in to_search:
            new |= node.get_connections()

        found |= new

    opposite_corners.append({first_corner, next(iter(corners - found))})
    opposite_corners.append(corners - opposite_corners[0])
    print(opposite_corners)

    scales: set[float] = set()
    for c in it.permutations(opposite_corners):
        for pair1 in it.permutations(c[0]):
            pair1 = list(pair1)
            for pair2 in it.permutations(c[1]):
                pair2 = list(pair2)
                one_coords = get_coordinates("1", [pair1, pair2], side_length)
                two_coords = get_coordinates("2", [pair1, pair2], side_length)
                three_coords = get_coordinates("3", [pair1, pair2], side_length)

                k = one_coords[0] / 47
                if (
                    k * one_coords[1] == 30
                    and k * two_coords[0] == 29
                    and k * two_coords[1] == 59
                    and k * three_coords[0] == 56
                    and k * three_coords[1] == 35
                ):
                    scales.add(k)

    print("SCALES", scales)

    print(len(edges), len(corners), len(nodes))
    for node in nodes - edges - corners:
        if len(node.get_connections()) != 4:
            raise Exception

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
