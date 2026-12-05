import itertools as it
import re
from enum import Enum, auto


class ButtonTypes(Enum):
    APPEND = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    TRANSLATE = auto()
    OCTAL = auto()
    BACKSPACE = auto()


class Button:
    num: int
    nums: tuple[int, int]
    button: str

    def __init__(self, button: str):
        self.button = button

        if m := re.match(r"\[([0-9]+)\]", button):
            self.type = ButtonTypes.APPEND
            self.num = int(m.group(1))
        elif m := re.match(r"\[\*([0-9]+)\]", button):
            self.type = ButtonTypes.MULTIPLY
            self.num = int(m.group(1))
        elif m := re.match(r"\[/([0-9]+)\]", button):
            self.type = ButtonTypes.DIVIDE
            self.num = int(m.group(1))
        elif m := re.match(r"\[([0-9]+)->([0-9]+)\]", button):
            self.type = ButtonTypes.TRANSLATE
            self.nums = int(m.group(1)), int(m.group(2))
        elif m := re.match(r"\[oct\]", button):
            self.type = ButtonTypes.OCTAL
        elif m := re.match(r"\[bksp\]", button):
            self.type = ButtonTypes.BACKSPACE
        else:
            raise ValueError(f"Invalid button: {button}")

    def _operate(self, num: int) -> int:
        snum = str(num)
        match self.type:
            case ButtonTypes.APPEND:
                return int(f"{num}{self.num}")
            case ButtonTypes.MULTIPLY:
                return num * self.num
            case ButtonTypes.DIVIDE:
                return num // self.num
            case ButtonTypes.TRANSLATE:
                return int(snum.replace(str(self.nums[0]), str(self.nums[1])))
            case ButtonTypes.OCTAL:
                return int(oct(num)[2:])
            case ButtonTypes.BACKSPACE:
                if len(snum) == 1:
                    return 0
                else:
                    return int(snum[:-1])

    def operate(self, num: int, cutoff=False):
        answer = self._operate(num)
        if cutoff and answer > 9999:
            return num

        return answer

    def __str__(self):
        return self.button

    def __repr__(self):
        return self.button


def task_one() -> int:
    with open("input", "r") as f:
        buttons = [Button(button.strip()) for button in f.readlines()[0].split()]

    nums: set[int] = set()
    for c in it.product(buttons, repeat=3):
        n = 0
        for button in c:
            n = button.operate(n)
            nums.add(n)

    return sum(nums)


def task_two() -> int:
    with open("input", "r") as f:
        buttons = [Button(button.strip()) for button in f.readlines()[0].split()]

    nums: set[int] = {0}
    new = nums.copy()
    while len(new) > 0:
        before = nums.copy()
        for n in new:
            for button in buttons:
                nums.add(button.operate(n, cutoff=True))
        new = nums - before

    return sum(nums)


def main():
    print(task_one())
    print(task_two())


if __name__ == "__main__":
    main()
