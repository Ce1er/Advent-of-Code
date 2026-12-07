from os import wait

import sympy as sym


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


def sim_sol():
    equations = []
    for l, instructions in get_instructions().items():
        for instruction in instructions:
            tokens = instruction.split(" ")
            match tokens[1]:
                case "at":
                    coords = tuple(map(int, tokens[2].split(",")))
                    assert len(coords) == 2
                    equations.append(
                        sym.Eq(sym.symbols(l + "i", integer=True), coords[0])
                    )
                    equations.append(
                        sym.Eq(sym.symbols(l + "j", integer=True), coords[1])
                    )
                case "between":
                    equations.append(
                        sym.Eq(
                            sym.symbols(tokens[4] + "i", integer=True)
                            - sym.symbols(l + "i", integer=True),
                            sym.symbols(l + "i", integer=True)
                            - sym.symbols(tokens[2] + "i", integer=True),
                        )
                    )
                    equations.append(
                        sym.Eq(
                            sym.symbols(tokens[4] + "j", integer=True)
                            - sym.symbols(l + "j", integer=True),
                            sym.symbols(l + "j", integer=True)
                            - sym.symbols(tokens[2] + "j", integer=True),
                        )
                    )
                case _:
                    offset = list(map(int, tokens[1].split(",")))
                    equations.append(
                        sym.Eq(
                            sym.symbols(l + "i", integer=True),
                            offset[0] + sym.symbols(tokens[3] + "i", integer=True),
                        )
                    )
                    equations.append(
                        sym.Eq(
                            sym.symbols(l + "j", integer=True),
                            offset[1] + sym.symbols(tokens[3] + "j", integer=True),
                        )
                    )

    print(len(equations))
    return sym.solve(equations, sym.symbols("Xi,Xj"))


if __name__ == "__main__":
    print(task_one())
    print(sim_sol())
