import os
from collections import Counter

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")

SEQUENCE = "roygbv"


with open(filename) as f:
    instructions = list(f.read().strip())


def get_distance(pos1, pos2):
    cur_idx = SEQUENCE.index(pos1)
    next_idx = SEQUENCE.index(pos2)
    if next_idx <= cur_idx:
        return len(SEQUENCE) - (cur_idx - next_idx)
    else:
        return (next_idx - cur_idx)


def main():
    pos = "r"
    distance = 0
    for next in instructions:
        distance += get_distance(pos, next)
        pos = next
    print(distance)


def main2():
    pos = "r"
    distance = 0
    available_instructions = Counter(instructions)
    while available_instructions.total():
        cur_idx = SEQUENCE.index(pos)
        best_choices = SEQUENCE[cur_idx::-1] + SEQUENCE[:cur_idx:-1]
        for cost, best_choice in enumerate(best_choices):
            if available_instructions[best_choice]:
                distance += len(SEQUENCE) - cost
                available_instructions[best_choice] -= 1
                pos = best_choice
                break
    print(distance)


if __name__ == "__main__":
    main()
    main2()
