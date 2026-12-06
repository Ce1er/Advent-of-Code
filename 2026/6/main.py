import itertools as it
import enum


class Directions(enum.Enum):
    LEFT = enum.auto()
    RIGHT = enum.auto()
    UP = enum.auto()
    DOWN = enum.auto()


class Node:
    def __init__(self, label: int) -> None:
        self.label = label

        self.connections: dict[Node, bool] = {}

        self.left = self
        self.right = self
        self.up = self
        self.down = self

    def connect(self, node, direction, bi_directional=True):
        match direction:
            case Directions.LEFT:
                if self.left is not self:
                    raise ValueError

                self.left = node
                if bi_directional:
                    node.connect(self, Directions.RIGHT, False)
            case Directions.RIGHT:
                if self.right is not self:
                    raise ValueError

                self.right = node
                if bi_directional:
                    node.connect(self, Directions.LEFT, False)
            case Directions.UP:
                if self.up is not self:
                    raise ValueError

                self.up = node
                if bi_directional:
                    node.connect(self, Directions.DOWN, False)
            case Directions.DOWN:
                if self.down is not self:
                    raise ValueError

                self.down = node
                if bi_directional:
                    node.connect(self, Directions.UP, False)

    def disconnect(self, direction):
        match direction:
            case Directions.LEFT:
                if self.left is not self:
                    x = self.left
                    self.left = self
                    x.disconnect(Directions.RIGHT)
            case Directions.RIGHT:
                if self.right is not self:
                    x = self.right
                    self.right = self
                    x.disconnect(Directions.LEFT)
            case Directions.UP:
                if self.up is not self:
                    x = self.up
                    self.up = self
                    x.disconnect(Directions.DOWN)
            case Directions.DOWN:
                if self.down is not self:
                    x = self.down
                    self.down = self
                    x.disconnect(Directions.UP)

    def connected_to(self, node):
        return (
            self.left is node
            or self.right is node
            or self.up is node
            or self.down is node
        )

    def right_sweep(self):
        x = self.right
        while x.right is not x:
            yield x
            x = x.right

    def up_sweep(self):
        x = self.up
        while x.up is not x:
            yield x
            x = x.up

    def down_sweep(self):
        x = self.down
        while x.down is not x:
            yield x
            x = x.down

    def left_sweep(self):
        x = self.left
        while x.left is not x:
            yield x
            x = x.left


class Matrix:
    def _get_instructions(self):
        with open("input", "r") as f:
            for line in f:
                yield from line.strip().split(",")

    def __init__(self) -> None:
        nodes = set()
        connections: list[tuple[int, int]] = []
        for instruction in self._get_instructions():
            if "-" in instruction:
                nums = tuple(map(int, instruction.split("-")))
                assert len(nums) == 2
                for n in nums:
                    nodes.add(n)

                connections.append(nums)

            else:
                nodes.add(int(instruction))

        self.nodes = {i: Node(i) for i in nodes}
        self.connections = connections

    def task_one(self):
        for directions in it.product(Directions, repeat=len(self.connections)):
            try:
                for i, d in enumerate(directions):
                    self.nodes[self.connections[i][0]].connect(
                        self.nodes[self.connections[i][1]], d
                    )

                self._search()
            except:
                pass

            for i, d in enumerate(directions):
                self.nodes[self.connections[i][0]].disconnect(d)

    def _is_solution(self) -> bool:
        root = next(iter(self.nodes.values()))
        ncols = len(list(root.right_sweep()))
        nodes = set()
        for row in root.down_sweep():
            count = 0
            for n in row.right_sweep():
                nodes.add(n)
                count += 1

            if count != ncols:
                return False

        if set(self.nodes.values()) - nodes != set():
            return False

        nrows = len(list(root.down_sweep()))
        nodes = set()
        for col in root.right_sweep():
            count = 0
            for n in col.down_sweep():
                nodes.add(n)
                count += 1

            if count != nrows:
                return False

        if set(self.nodes.values()) - nodes != set():
            return False

        return True

    def _search(self) -> None:
        if self._is_solution():
            # print("bye")
            return
        # else:
        #     print("hi")

        for n1, n2 in it.combinations(self.nodes.values(), 2):
            # print(n1, n2)
            if not n1.connected_to(n2):
                for direction in Directions:
                    try:
                        n1.connect(n2, direction)
                        self._search()
                    except:
                        pass

                    n1.disconnect(direction)


def main():
    matrix = Matrix()
    matrix.task_one()


if __name__ == "__main__":
    main()
