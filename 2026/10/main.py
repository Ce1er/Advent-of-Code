import itertools as it
import copy
from typing import reveal_type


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
        self.height = len(self.maze)
        self.width = len(self.maze[0])

    def is_solution(self, coord):
        shelters = self.shelters
        for maze_coord in it.batched(coord, n=2):
            shelters.remove(maze_coord)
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
        for coord in new:
            for direction in self.directions:
                location = self.add_coords(coord, direction)


def task_two(mazes):
    # I know that I must end at a shelter
    # So probably work backwards from there
    # Despite what the description says robots aren't going to collide anyway with this input so don't worry about it
    # For some reason part of my is saying make an N-dimensional hypermaze but idk how that would work
    # I also don't know how I would make this into a single graph
    # I could do a state transition graph? That doesn't seem too helpful though.

    # I know from working backwards it isn't going to be a direction which makes no progress for any of them
    # I cannot think of any other assumptions

    # In each region each robot can only reach one shelter and are in their own mazes with relative start position and end shelter position the same. I could try to use that.

    # I could represent each maze as a finite state machine
    # Can you merge those?

    # Ultimitely I want to find a way to get dijkstras to work

    # I could find a solution for one maze then try to extend it to also solve other mazes while ensuring it still works for the original
    # But how tf would I even do that

    # I could get the sequences needed to solve every puzzle then somehow merge them
    # I think that's probably it

    # I can assume one route for each maze which is nice
    # I can represent solutions by needing n of a certain direction
    # e.g. DDDDRRRR would be 4D4R
    # A solution needs to ultimately become that. If there are movements in between they must have no net result

    # I'll have a dictionary with the direction string as key. This will have n^4 items where n is the length of the solution
    # Brute forcing is actually kinda managable maybe lol?
    # I can get a lower bound for the length based on the longest puzzle.
    # I can use heuristics to make better choices and I think that would work for the input but I don't think it solves general case
    # If 2 direction strings end in the same coordinates then use the shorter one
    # I do actually think coordinates for the key might make more sense and then the value is the shortest direction string resulting in those coordinates
    # Sure the number of potential coordinates is way more but if we only make those entries when we find the direction string it will be managable

    for maze in mazes:
        hypermaze = Hypermaze(maze)
        # print(hypermaze.is_solution((5, 5, 5, 11, 5, 17)))

        hypermaze.solve()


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
