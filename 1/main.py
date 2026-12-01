import os
from collections import Counter
from math import prod

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")


def main():
    with open(filename) as f:
        counter = Counter((line.strip() for line in f.readlines()))
        print(prod(int(v) for v, c in counter.most_common(3)))
        print(prod(int(v) for v, c in counter.most_common()[:-4:-1]))


if __name__ == "__main__":
    main()
