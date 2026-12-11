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


def task_two_helper(
    instructions, target: int, acc=None, reversal_done=False
) -> set[int]:
    if not reversal_done:
        instructions = instructions[::-1]

    if len(instructions) == 0:
        if acc == 0:
            return {acc}
        else:
            return set()

    if acc is None:
        acc = target

    answers = set()
    for i, instruction in enumerate(instructions):
        if "if" in instruction:
            operation, condition = instruction.split("if")
        else:
            operation = instruction
            condition = None

        # I think this may be wrong since we are working backwards
        if condition is not None:
            # Branch one time with the remaining instructions and the condition
            # set to true. And another with the condition false.
            answers |= task_two_helper(instructions[i + 1 :], acc, target, True)
            tmp = instructions[i:]
            tmp[0] = tmp[0].split(" if ")[0]
            answers |= task_two_helper(tmp, acc, target, True)

        acc = operate(operation, acc, inverse=True)

    return answers


def task_two(instructions: list[str], target: int):
    return len(task_two_helper(instructions, target))


def main():
    with open("input", "r") as f:
        lines = [x.strip() for x in f if x != "\n"]

    # print(task_one(lines, 2026))
    print(task_two(lines, 2026))


if __name__ == "__main__":
    main()
