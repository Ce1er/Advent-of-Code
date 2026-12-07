class Node:
    def __init__(self):
        self.coords = None
        self.offset = None
        self.between = None

    def set_coords(self, coords):
        self.coords = coords

    def set_from(self, offset, other):
        self.offset = (offset, other)

    def set_between(self, node1, node2):
        self.between = node1, node2

    def _get_coords(self):
        if self.coords is not None:
            return self.coords

        if self.offset is not None and self.offset[1]:
            c1 = self.offset[0]
            c2 = self.offset[1]._get_coords()
            if c2 is not None:
                return c1[0] + c2[0], c1[1] + c2[1]

        if self.between is not None:
            c1 = self.between[0]._get_coords()
            c2 = self.between[1]._get_coords()
            if c1 is not None and c2 is not None:
                return (c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2

        return None

    def get_coords(self):
        return self._get_coords()


class Locations:
    def add_nodes(self, nodes: list[str]):
        for n in nodes:
            if self.nodes.get(n) is None:
                self.nodes[n] = Node()

    def __init__(self) -> None:
        self.nodes: dict[str, Node] = {}

        with open("input", "r") as f:
            for line in f:
                tokens = line.strip().split(" ")
                self.add_nodes([tokens[0]])

                if "at" in line:
                    self.nodes[tokens[0]].set_coords(
                        list(map(int, tokens[3].split(",")))
                    )
                elif "between" in line:
                    self.add_nodes([tokens[3], tokens[5]])
                    self.nodes[tokens[0]].set_between(
                        self.nodes.get(tokens[3]), self.nodes.get(tokens[5])
                    )
                elif "from" in line:
                    self.add_nodes([tokens[2], tokens[4]])
                    offset = list(map(int, tokens[2].split(",")))
                    self.nodes[tokens[0]].set_from(offset, self.nodes[tokens[4]])

    def search(self, location: str):
        return self.nodes[location].get_coords()


if __name__ == "__main__":
    locations = Locations()
    print(locations.search("SHOVEL"))
    print(locations.search("X"))
