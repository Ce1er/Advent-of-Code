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
    return search("X", get_instructions())


if __name__ == "__main__":
    print(task_one())
    print(task_two())
