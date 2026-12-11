def condition_true(condition, acc):
    condition = condition.strip().split(" ")
    if len(condition) != 3 and condition[0] != "acc":
        raise ValueError

    n = int(condition[2])

    match condition[1]:
        case "<":
            return acc < n
        case ">":
            return acc > n
        case _:
            raise ValueError


def operate(operation, acc):
    operation = operation.strip().split(" ")
    if operation[0] != "acc" or operation[1] != "=":
        raise ValueError

    if operation[2] == "acc" and operation[3] == "+":
        return acc + int(operation[4])
    elif operation[3] == "-" and operation[4] == "acc":
        return int(operation[2]) - acc
    else:
        raise ValueError


def split_instruction(instruction: str) -> tuple[str, str | None]:
    if "if" in instruction:
        out = tuple(instruction.split(" if "))
        assert len(out) == 2
        return out
    else:
        return instruction, None


def task_one(instructions: list[str], acc: int) -> int:
    for instruction in instructions:
        operation, condition = split_instruction(instruction)

        if condition is not None and not condition_true(condition, acc):
            continue

        acc = operate(operation, acc)
    return acc


def task_two(instructions: list[str], target: int):
    for instruction in instructions:
        operation, condition = split_instruction(instruction)
        print(condition)

    return -1


def main():
    with open("input", "r") as f:
        lines = [x.strip() for x in f if x != "\n"]

    # print(task_one(lines, 2026))
    print(task_two(lines, 2026))


if __name__ == "__main__":
    main()
