import os

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")

TREES = set()
GRID_SIZE = ()

with open(filename) as f:
    for y, row in enumerate(f.readlines()):
        for x, mark in enumerate(row.strip()):
            if mark == "#":
                TREES.add((x, y))
    GRID_SIZE = (x + 1, y + 1)


def main():
    squares = 0
    for y in range(GRID_SIZE[1] - 1):
        for x in range(GRID_SIZE[0] - 1):
            if (x, y) in TREES:
                for side in range(1, GRID_SIZE[0] - x):
                    if (x, y + side) in TREES and \
                        (x + side, y) in TREES and \
                            (x + side, y + side) in TREES:
                        squares += 1
    print(squares)


def main2():
    squares = 0
    for x, y in TREES:
        for side in range(1, GRID_SIZE[0] - x):
            for rotating_side in range(GRID_SIZE[1]):
                if (x - rotating_side, y + side) in TREES and \
                    (x + side, y + rotating_side) in TREES and \
                        (x + side - rotating_side, y + side + rotating_side) in TREES:
                    squares += 1
    print(squares)


if __name__ == "__main__":
    main()
    main2()
