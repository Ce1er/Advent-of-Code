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


def operate(operation, acc, inverse=False):
    operation = operation.strip().split(" ")
    if operation[0] != "acc" or operation[1] != "=":
        raise ValueError

    if operation[2] == "acc" and operation[3] == "+":
        if not inverse:
            return acc + int(operation[4])
        else:
            return acc - int(operation[4])
    elif operation[3] == "-" and operation[4] == "acc":
        return int(operation[2]) - acc
    else:
        raise ValueError


def task_one(instructions: list[str], acc: int) -> int:
    for instruction in instructions:
        if "if" in instruction:
            operation, condition = instruction.split("if")
        else:
            operation = instruction
            condition = None

        if condition is not None and not condition_true(condition, acc):
            continue

        acc = operate(operation, acc)
    return acc


def task_two(instructions: list[str], target: int):
    acc = target
    for instruction in instructions[::-1]:
        if "if" in instruction:
            operation, condition = instruction.split("if")
        else:
            operation = instruction
            condition = None

        if condition is not None and not condition_true(condition, acc):
            continue

        acc = operate(operation, acc, inverse=True)

    return acc


def main():
    with open("input", "r") as f:
        lines = [x.strip() for x in f if x != "\n"]

    # print(task_one(lines, 2026))
    print(task_two(lines, 2026))


if __name__ == "__main__":
    main()
