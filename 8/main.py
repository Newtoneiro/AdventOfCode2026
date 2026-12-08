import os
from math import isqrt

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, 'input.txt')


with open(filename) as f:
    SEED = f.readline().split(":")[1].strip()
    PASS_START = int(f.readline().split(":")[1].strip())
    PASS_LEN = int(f.readline().split(":")[1].strip())


def main():
    i = 0
    buffor = SEED
    while len(buffor) < PASS_START + PASS_LEN:
        for j in reversed(range(i + 1)):
            buffor += buffor[i + j]
        i += 1
    print(buffor[PASS_START-1:PASS_START-1+PASS_LEN])


def backtrack(idx):
    seed_len = len(SEED)

    if idx < seed_len:
        return SEED[idx]

    n = idx - seed_len
    step_when_added = (isqrt(8 * n + 1) + 1) // 2

    first_idx_of_step_when_added = seed_len + (step_when_added * (step_when_added - 1) // 2)
    distance_from_first_idx = idx - first_idx_of_step_when_added
    previous_occurence = (2 * step_when_added - 2) - distance_from_first_idx
    return backtrack(previous_occurence)


def main2():
    DIFFERENCE = 100000000000000
    password = "".join(backtrack(PASS_START - 1 + i + DIFFERENCE) for i in range(PASS_LEN))
    print(password)


if __name__ == "__main__":
    main()
    main2()
