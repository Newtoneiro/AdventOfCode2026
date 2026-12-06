import os
import re
from collections import deque
from abc import ABC, abstractmethod
from typing import Optional
from itertools import product

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")

with open(filename) as f:
    INSTRUCTIONS = [l for l in f.read().split(" ")]


class Button(ABC):
    def __init__(self, val=None):
        self.val = val

    @staticmethod
    def parse(inp) -> Optional['Button']:
        pass

    @abstractmethod
    def compute(self, inp):
        pass


class Appender(Button):
    @staticmethod
    def parse(inp):
        m = re.search(r"\[(\d)\]", inp)
        if not m:
            return False
        return Appender(int(m.group(1)))

    def compute(self, inp):
        if inp == 0:
            return self.val
        else:
            return inp * 10 + self.val


class Multiplier(Button):
    @staticmethod
    def parse(inp):
        m = re.search(r"\[\*(\d)\]", inp)
        if not m:
            return None
        return Multiplier(int(m.group(1)))

    def compute(self, inp):
        return inp * self.val


class Divider(Button):
    @staticmethod
    def parse(inp):
        m = re.search(r"\[\/(\d)\]", inp)
        if not m:
            return None
        return Divider(int(m.group(1)))

    def compute(self, inp):
        return inp // self.val


class Replacer(Button):
    @staticmethod
    def parse(inp):
        m = re.search(r"\[(\d)->(\d)\]", inp)
        if not m:
            return None
        return Replacer((m.group(1), m.group(2)))

    def compute(self, inp):
        if inp == 0:
            return int(self.val[1])
        else:
            return int(str(inp).replace(self.val[0], str(self.val[1])))


class Oct(Button):
    @staticmethod
    def parse(inp):
        return Oct() if inp == "[oct]" else None

    def compute(self, inp):
        return int(str(oct(inp))[2:])


class Backspace(Button):
    @staticmethod
    def parse(inp):
        return Backspace() if inp == "[bksp]" else None

    def compute(self, inp):
        if inp < 10:
            return 0
        return int(str(inp)[:-1])


BUTTONS = []
for schema in INSTRUCTIONS:
    for cls in Button.__subclasses__():
        check = cls.parse(schema)
        if check:
            BUTTONS.append(check)
            break


def main():
    MAX_PERMUTATIONS = 3
    perms = []
    for n in range(1, MAX_PERMUTATIONS + 1):
        perms.extend(product(BUTTONS, repeat=n))

    outputs = set()
    for button_order in perms:
        val = 0
        for button in button_order:
            val = button.compute(val)
        outputs.add(val)

    print(sum(outputs))


def main2():
    MAP = {}
    queue = deque([0])
    while queue:
        val = queue.pop()
        for button in BUTTONS:
            if (val, button) in MAP:
                continue
            else:
                out = button.compute(val)
                if out >= 10000:
                    out = val
                MAP[(val, button)] = out
                queue.append(out)
    print(sum(set(MAP.values())))


if __name__ == "__main__":
    main()
    main2()
