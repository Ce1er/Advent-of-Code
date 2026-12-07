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


def sim_sol(target: str):
    equations = []
    symbols: dict[str, tuple] = {}
    for l, instructions in get_instructions().items():
        for instruction in instructions:
            tokens = instruction.split(" ")
            if l not in symbols:
                symbols[l] = sym.symbols(l + "i", integer=True), sym.symbols(
                    l + "j", integer=True
                )
            match tokens[1]:
                case "at":
                    coords = tuple(map(int, tokens[2].split(",")))
                    assert len(coords) == 2
                    equations.append(sym.Eq(symbols[l][0], coords[0]))
                    equations.append(sym.Eq(symbols[l][1], coords[1]))
                case "between":
                    if tokens[4] not in symbols:
                        symbols[tokens[4]] = sym.symbols(
                            tokens[4] + "i", integer=True
                        ), sym.symbols(tokens[4] + "j", integer=True)
                    if tokens[2] not in symbols:
                        symbols[tokens[2]] = sym.symbols(
                            tokens[2] + "i", integer=True
                        ), sym.symbols(tokens[2] + "j", integer=True)

                    equations.append(
                        sym.Eq(
                            symbols[tokens[4]][0] - symbols[l][0],
                            symbols[l][0] - symbols[tokens[2]][0],
                        )
                    )
                    equations.append(
                        sym.Eq(
                            symbols[tokens[4]][1] - symbols[l][1],
                            symbols[l][1] - symbols[tokens[2]][1],
                        )
                    )
                case _:
                    if tokens[3] not in symbols:
                        symbols[tokens[3]] = sym.symbols(
                            tokens[3] + "i", integer=True
                        ), sym.symbols(tokens[3] + "j", integer=True)

                    offset = list(map(int, tokens[1].split(",")))
                    equations.append(
                        sym.Eq(symbols[l][0], offset[0] + symbols[tokens[3]][0])
                    )
                    equations.append(
                        sym.Eq(symbols[l][1], offset[1] + symbols[tokens[3]][1])
                    )

    has_target = list(
        filter(
            lambda x: (symbols[target][0] in x.free_symbols)
            or (symbols[target][1] in x.free_symbols),
            equations,
        )
    )

    # Assume those are consistent and add on more
    consistent_eqs = set(has_target)
    before = -1
    while before < len(consistent_eqs):
        before = len(consistent_eqs)
        print(before)
        for eq in equations:
            if eq in consistent_eqs:
                continue

            tmp = consistent_eqs.copy()
            tmp.add(eq)
            if len(solution := sym.solve(tmp)) > 0:
                print(solution)
                try:
                    return solution[symbols[target][0]], solution[symbols[target][1]]
                except:
                    pass

                consistent_eqs.add(eq)
                print(len(consistent_eqs))


if __name__ == "__main__":
    print(task_one())
    print(sim_sol("X"))
