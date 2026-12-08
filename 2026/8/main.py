def create_seed(seed: str, target_length: int, n: int = 1):
    if len(seed) > target_length:
        return seed

    return create_seed(
        seed + seed[n - 1 : 2 * n - 1][::-1],
        target_length,
        n + 1,
    )


def read_input() -> dict[str, str]:
    output = {}
    with open("input", "r") as f:
        for line in f:
            tokens = line.split(":")
            output[tokens[0]] = tokens[1].strip()
    return output


def create_password(start_seed: str, start: int, length: int):
    seed = create_seed(start_seed, start + length)
    return seed[start - 1 : start - 1 + length]


def main():
    args = read_input()
    seed = args["Seed"]
    start = int(args["Password start"])
    length = int(args["Password length"])
    print(create_password(seed, start, length))
    # print(create_password(seed, start + 100000000000000, length))


if __name__ == "__main__":
    main()
