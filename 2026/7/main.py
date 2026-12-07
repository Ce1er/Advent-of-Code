class Locations:
    def __init__(self) -> None:
        location_instructions: dict[str, list[str]] = {}

        with open("input", "r") as f:
            for line in f:
                parts = line.strip().split(" ", 1)
                if location_instructions.get(parts[0]) == None:
                    location_instructions[parts[0]] = []

                location_instructions[parts[0]].append(parts[1])

        self.location_instructions = location_instructions

    def search(self, location: str):
        instructions = self.location_instructions.get(location)
        if instructions is None:
            return None

        for instruction in instructions:
            tokens = instruction.split(" ")
            match tokens[1]:
                case "at":
                    coords = tuple(map(int, tokens[2].split(",")))
                    assert len(coords) == 2
                    return coords
                case "between":
                    c1 = self.search(tokens[2])
                    c2 = self.search(tokens[4])
                    if c1 is None or c2 is None:
                        continue

                    return (c1[0] + c2[0]) // 2, (c1[1] + c2[1]) // 2
                case _:
                    coords = self.search(tokens[3])
                    if coords is None:
                        continue

                    offset = list(map(int, tokens[1].split(",")))
                    return coords[0] + offset[0], coords[1] + offset[1]

        return None


if __name__ == "__main__":
    locations = Locations()
    print(locations.search("SHOVEL"))
    print(locations.search("X"))
