import itertools as it


def num_instructions(barcode) -> int:
    positions: dict[str, set[int]] = {}
    for i, letter in enumerate(barcode):
        if letter == "?":
            continue

        if positions.get(letter) == None:
            positions[letter] = set()

        positions[letter].add(i)

    n = 1
    while True:
        for c in it.combinations_with_replacement(positions.values(), 2):
            if c[0] == c[1]:
                continue

            mod = lambda x: x % n
            if set(map(mod, c[0])) & set(map(mod, c[1])) != set():
                break
        else:
            return n

        n += 1


def task_1() -> int:
    with open("input", "r") as f:
        barcodes = [x.strip() for x in f]

    return sum(map(num_instructions, barcodes))


def task_2() -> int:
    with open("input", "r") as f:
        barcode = f.read().replace("\n", "")

    return num_instructions(barcode)


if __name__ == "__main__":
    print(task_1())
    print(task_2())
