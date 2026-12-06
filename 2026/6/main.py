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


def task_one() -> int:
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

    corners = set(filter(lambda x: x.is_corner(), nodes.values()))

    edges = set(filter(lambda x: x.is_edge(), nodes.values()))

    side_length = (len(edges) // 4) + 2
    distance = side_length // 2

    # The middle will be the only one within `distance` of all corners.
    middle = set(nodes.values())
    for corner in corners:
        searched: set[Node] = set()
        new = {corner}
        for i in range(distance + 1):
            found = set()
            for node in new:
                found |= node.get_connections()

            new = found - searched
            searched |= found

        print("b", len(middle))
        middle &= searched
        print("a", len(middle))

    print(len(corners), len(middle))
    assert len(middle) == 1

    return next(iter(middle)).label


if __name__ == "__main__":
    print(task_one())
