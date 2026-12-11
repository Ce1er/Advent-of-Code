import functools
import itertools as it
from collections.abc import Callable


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
    print(operation)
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


def apply_functions(functions, x):
    for function in functions:
        x = function(x)
    return x


def binary_search(arr, x, functions):
    i = arr.start + len(arr) // 2
    num = apply_functions(functions, i)
    print(i, num)
    if i != len(arr) and num == x:
        return i
    else:
        return None


def task_two(instructions: list[str], target: int):
    critical_values = set()
    for instruction in instructions:
        _operation, condition = split_instruction(instruction)
        if condition is not None:
            num = int(condition.split(" ")[2])
            if condition[1] == ">":
                num += 1
            critical_values.add(num)

    range_map: dict[range, list[Callable]] = {}
    int_max = 2**32 - 1
    critical_values |= {int_max, -int_max}
    for value in it.pairwise(sorted(critical_values)):
        if len(value) == 2:
            range_map[range(value[0], value[1])] = []
        else:
            range_map[range(value[0], int_max)] = []

    for instruction in instructions:
        operation, condition = split_instruction(instruction)
        if condition is not None:
            condition = condition.split(" ")
            other = int(condition[2]) - 1
            if condition[1] == "<":
                other -= 1
            # FIXME: This is adding the wrong functions
            for k, v in range_map.items():
                n = apply_functions(v, other)
                if (
                    n in k
                    or condition[1] == "<"
                    and n < k.stop
                    or condition[1] == ">"
                    and n > k.start
                ):
                    v.append(functools.partial(operate, operation))
        else:
            for v in range_map.values():
                v.append(functools.partial(operate, operation))

    answers = set()
    for k, v in range_map.items():
        if NUM_TO_TRY in k:
            print(apply_functions(v, NUM_TO_TRY))
            print(v)
            return
        n = binary_search(k, target, v)
        if n is not None:
            answers.add(n)

    return len(answers)


NUM_TO_TRY = 1000


def main():
    with open("input", "r") as f:
        lines = [x.strip() for x in f if x != "\n"]

    print(task_one(lines, NUM_TO_TRY))
    print(task_two(lines, 0))


if __name__ == "__main__":
    main()
