import itertools as it
import copy
from typing import reveal_type
import numpy as np


# Allows robots that can go to multiple shelters.
# This isn't actually needed for the input.
def get_best(robot_to_shelter) -> int:
    if len(robot_to_shelter) == 0:
        return 0

    distances = []
    for robot, shelters in robot_to_shelter.items():
        for shelter, distance in shelters.items():
            new = copy.deepcopy(robot_to_shelter)
            new.pop(robot)
            distances.append(get_best(new) + distance)
        break

    return min(distances)


def min_instructions(maze) -> int:
    robots = {}
    shelters = []

    for y, row in enumerate(maze):
        for x, char in enumerate(row):
            match char:
                case "@":
                    robots.update({(y, x): {}})
                case "S":
                    shelters.append((y, x))

    DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for robot in robots:
        coords: set[tuple[int, int]] = {robot}
        distances: dict[tuple[int, int], int] = {}
        distance = 0

        new_coords = coords
        while new_coords != set():
            distance += 1
            new_coords = set()
            for coord in coords:
                for direction in DIRECTIONS:
                    location = coord[0] + direction[0], coord[1] + direction[1]
                    if maze[location[0]][location[1]] == "#":
                        continue

                    if location not in distances:
                        distances[location] = distance
                        new_coords.add(location)

            coords |= new_coords

        robots[robot] = distances

    robot_to_shelter: dict[tuple[int, int], dict[tuple[int, int], int]] = {}

    for shelter in shelters:
        for robot, distances in robots.items():
            distance = distances.get(shelter)
            if distance is not None:
                if robot_to_shelter.get(robot) is None:
                    robot_to_shelter[robot] = {}
                robot_to_shelter[robot][shelter] = distance

    return get_best(robot_to_shelter)


def task_one(mazes):
    # Brief says robots can't occupy the same tile
    # That's impossible for the input given so I'm just going to ignore that
    total = 1
    for maze in mazes:
        total *= min_instructions(maze)

    return total


class Hypermaze:
    """Represents a maze with each robot taking their own two dimensions."""

    def _get_directions(self):
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        out = []
        for direction in directions:
            out.append(tuple(it.chain.from_iterable(it.repeat(direction, self.n))))

        return out

    def __init__(self, maze: list[str]) -> None:
        robots: list[tuple[int, int]] = []
        shelters: list[tuple[int, int]] = []

        for y, row in enumerate(maze):
            for x, char in enumerate(row):
                match char:
                    case "@":
                        robots.append((y, x))
                    case "S":
                        shelters.append((y, x))

        self.maze = maze
        self.robots = robots
        self.shelters = shelters
        self.n = len(robots)
        self.directions = self._get_directions()
        self.origin = tuple(it.chain.from_iterable(self.robots))
        self.solution = tuple(it.chain.from_iterable(self.shelters))
        assert self.is_solution(self.solution), self.solution
        self.height = len(self.maze)
        self.width = len(self.maze[0])

    def is_solution(self, coord):
        shelters = self.shelters
        for maze_coord in it.batched(coord, n=2):
            if maze_coord in shelters:
                shelters.remove(maze_coord)
            else:
                return False
        return len(shelters) == 0

    def add_coords(self, coord1, coord2):
        """Adds coord2 to coord1. Doesn't modify if the movement is impossible."""
        if len(coord1) != len(coord2):
            raise ValueError

        coord1 = list(it.batched(coord1, n=2))
        coord2 = list(it.batched(coord2, n=2))
        coord3 = []
        for i in range(len(coord1)):
            c1 = coord1[i]
            c2 = coord2[i]
            c3 = []
            for j in range(len(c1)):
                c3.append(c1[j] + c2[j])

            if (
                c3[0] < self.height
                and c3[1] < self.width
                and c3[0] >= 0
                and c3[1] >= 0
                and self.maze[c3[0]][c3[1]] != "#"
            ):
                coord3.append(c3)
            else:
                coord3.append(c1)

        return tuple(it.chain.from_iterable(coord3))

    def solve(self):
        new = {self.origin}
        distances = set()
        distance = 0
        while hash(self.solution) not in distances:
            distance += 1
            print(distance, len(distances))

            found = set()
            for coord in new:
                for direction in self.directions:
                    location = self.add_coords(coord, direction)
                    if location not in distances:
                        found.add(location)
                        distances.add(hash(location))

            new = found

        return distance


def task_two(mazes):
    answer = 1
    for maze in mazes:
        # hypermaze = Hypermaze(maze)
        # answer *= hypermaze.solve()
        graphmaze = GraphMaze(maze)
    return answer


class GraphMaze:
    def __init__(self, maze) -> None:
        maze2 = []
        for line in maze:
            maze2.append(list(line))

        arr = np.array(maze2)
        robots = np.argwhere(arr == "@")
        shelters = np.argwhere(arr == "S")

        sub_mazes = []
        for i in range(len(robots)):
            print(robots[i], shelters[i])
            sub_mazes.append(
                arr[
                    robots[i][0] : shelters[i][0] + 1, robots[i][1] : shelters[i][1] + 1
                ]
            )

        nodes = []
        shape = sub_mazes[0].shape
        for i in range(shape[0]):
            for j in range(shape[1]):
                if i % 2 == 0 and j % 2 == 0:
                    nodes.append((i, j))

        print(nodes)
        for m in sub_mazes:
            # These are accessible in every submaze
            for node in nodes:
                assert m[*node] != "#"

            for c in it.combinations(nodes, r=2):
                n1 = np.array(c[0])
                n2 = np.array(c[1])
                diff = n1 - n2
                if not ((-2 in diff or 2 in diff) and 0 in diff):
                    continue

                mid = (n1 + n2) // 2
                print(n1, n2, diff, mid)
                print(m[*mid])

                if m[*mid] == ".":
                    # Create a connection
                    # Traversal can either fully go to a connection or go halfway
                    # There are certain nodes which are always walls which they won't be able to go through
                    # The solution can consider the nodes each robot must pass through *somehow*
                    pass


def main():
    mazes = [[]]

    with open("input", "r") as f:
        for line in f:
            if line == "\n":
                mazes.append([])
            else:
                mazes[-1].append(line.strip())

    # print(task_one(mazes))
    print(task_two(mazes))


if __name__ == "__main__":
    main()


####################
##@#...#@....#@....#
##.#.#.#.###.#.#####
##...#.#.#.#.#.#...#
##.#####.#.#.#.#.#.#
##....S#...#S#...#S#
####################

####################
##@#678#@1234#@1234#
##1#5#9#1###5#1#####
##234#0#2#8#6#2#890#
##3#####3#7#7#3#7#1#
##4567S#456#S#456#S#
####################

# (1,0)=(1,1,1)
# (0,1)=(-,1,1)
# (2,4)=(10,6,10)
