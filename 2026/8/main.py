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


def task_one(start_seed: str, start: int, length: int):
    seed = create_seed(start_seed, start + length)
    return seed[start - 1 : start - 1 + length]


def get_n_for_index(index: int, len_start_seed: int):
    index += 1
    target = 2 * (index - len_start_seed)
    n = int(target**0.5)
    while (n * (n + 1)) < target:
        n += 1
    return n


def get_char(start_seed: str, index):
    if index < len(start_seed):
        return start_seed[index]

    n = get_n_for_index(index, len(start_seed))
    n_before = n - 1
    start_group = len(start_seed) + (n_before * (n_before + 1)) // 2
    position = index - start_group
    flipped_position = n - 1 - position

    return get_char(start_seed, n + flipped_position - 1)


def task_two(start_seed: str, start: int, length: int):
    out = ""
    for i in range(start, start + length):
        out += get_char(start_seed, i - 1)
    return out


def main():
    args = read_input()
    seed = args["Seed"]
    start = int(args["Password start"])
    length = int(args["Password length"])
    print(task_one(seed, start, length))
    print(task_two(seed, start + 100000000000000, length))


if __name__ == "__main__":
    main()
