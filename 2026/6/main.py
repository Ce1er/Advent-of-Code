import itertools as it
import numpy as np


def task_one():
    connections: dict[int, set[int]] = {}
    with open("input", "r") as f:
        for line in f:
            light, cons = line.strip().split("-")
            cons = set(map(int, cons.split(",")))
            connections[int(light)] = cons

            for n in cons:
                if connections.get(n) is None:
                    connections[n] = set()

    side_length = int(len(connections) ** 0.5)
    if side_length**2 != len(connections):
        raise Exception

    print(len(connections))
    for c in it.permutations(connections.keys()):
        grid = np.array(c).reshape(side_length, side_length)
        correct = True

        for light, cons in connections.items():
            location = np.where(grid == light)
            # print(location)
            not_found = set(cons)
            # print(not_found)
            for direction in it.product((-1, 0, 1), repeat=2):
                if not_found == set():
                    break

                if direction == (0, 0):
                    continue

                search_location = (
                    int(direction[0] + location[0][0]),
                    int(direction[1] + location[1][0]),
                )
                if (
                    search_location[0] >= 0
                    and search_location[1] >= 0
                    and search_location[0] < side_length
                    and search_location[1] < side_length
                ):
                    # not_found[grid[*search_location]] = True
                    num = grid[*search_location]
                    not_found = not_found - {int(num)}
            else:
                correct = False

        if correct:
            return grid[side_length // 2, side_length // 2]


if __name__ == "__main__":
    print(task_one())

# Idea
# Work out the "chains"
# Find every way to place those in a grid
# Start with the head of longest chain and place somewhere random
# Recursive call that places next in random location
# If it is impossible to place it then backtrack
# Once it has been placed do the same for the next chain
# If it turns out to be impossible then backtrack

# That would work but still very very slowly
# I think it is gonna have to be a graph solution
# Create a graph with all the nodes and connections
# Then somehow plop that into a 2d grid
# The example has really nice connections, everything is connected. And actually that is stated in the question, way easier than I thought lol.
# Find the corners which will be the only with 2 connections and just work your way inwards.
