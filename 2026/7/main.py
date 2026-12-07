def search(
    location: str, location_instructions: dict[str, list[str]]
) -> tuple[int, int]:
    instructions = location_instructions.get(location)
    if instructions is None:
        return

    for instruction in instructions:
        tokens = instruction.split(" ")
        match tokens[1]:
            case "at":
                coords = tuple(map(int, tokens[2].split(",")))
                assert len(coords) == 2
                return coords
            case "between":
                c1 = search(tokens[2], location_instructions)
                c2 = search(tokens[4], location_instructions)
                if c1 is None or c2 is None:
                    return

                return (c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2
            case _:
                coords = search(tokens[3], location_instructions)
                if coords is None:
                    return

                offset = list(map(int, tokens[1].split(",")))
                return coords[0] + offset[0], coords[1] + offset[1]

    raise Exception


def get_instructions():
    location_instructions: dict[str, list[str]] = {}

    with open("input", "r") as f:
        for line in f:
            parts = line.strip().split(" ", 1)
            if location_instructions.get(parts[0]) == None:
                location_instructions[parts[0]] = []
            location_instructions[parts[0]].append(parts[1])

    return location_instructions


def task_one():
    return search("SHOVEL", get_instructions())


def task_two():
    locations: dict[str, tuple[int, int]] = {}
    for l, instructions in get_instructions().items():
        for instruction in instructions:
            tokens = instruction.split(" ")
            if tokens[1] == "at":
                coords = tuple(map(int, tokens[2].split(",")))
                assert len(coords) == 2
                locations[l] = coords

    before = 0
    while "X" not in locations and len(locations) > before:
        before = len(locations)
        for l, instructions in get_instructions().items():
            for instruction in instructions:
                tokens = instruction.split(" ")
                if tokens[2] == "from":
                    coords = locations.get(tokens[3])

                    offset = list(map(int, tokens[1].split(",")))
                    if coords is not None:
                        locations[l] = coords[0] + offset[0], coords[1] + offset[1]
                    elif (c := locations.get(l)) is not None:
                        locations[tokens[3]] = (
                            c[0] - offset[0],
                            c[1] - offset[1],
                        )

        for l, instructions in get_instructions().items():
            for instruction in instructions:
                tokens = instruction.split(" ")
                if tokens[1] == "between":
                    c1 = locations.get(tokens[2])
                    c3 = locations.get(tokens[4])
                    if c1 is not None and c3 is not None:
                        locations[l] = (c1[0] + c3[0]) // 2, (c1[1] + c3[1]) // 2
                    elif c1 is not None and (c2 := locations.get(l)) is not None:
                        locations[tokens[4]] = 2 * c2[0] - c1[0], 2 * c2[1] - c1[1]
                    elif c3 is not None and (c2 := locations.get(l)) is not None:
                        locations[tokens[2]] = c2[0] - 2 * c3[0], c2[1] - 2 * c3[0]

    print(len(locations))


if __name__ == "__main__":
    print(task_one())
    print(task_two())

