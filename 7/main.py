import os
import re
from collections import deque, defaultdict
from z3 import Real, Solver, sat


dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")


AT      = re.compile(r"^(\w+) is at (-?\d+),(-?\d+)$")
OFFSET  = re.compile(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$")
BETWEEN = re.compile(r"^(\w+) is between (\w+) and (\w+)$")

ALL_POINTS = set()
COORDINATES = {}
UNKNOWNS = defaultdict(list)

with open(filename) as f:
    for line in f.readlines():
        if m := AT.match(line):
            COORDINATES[m.group(1)] = (int(m.group(2)), int(m.group(3)))
            ALL_POINTS.add(m.group(1))
        elif m := OFFSET.match(line):
            UNKNOWNS[m.group(1)].append(("offset", m.group(4), int(m.group(2)), int(m.group(3))))
            ALL_POINTS.add(m.group(1))
            ALL_POINTS.add(m.group(4))
        elif m := BETWEEN.match(line):
            UNKNOWNS[m.group(1)].append(("between", m.group(2), m.group(3)))
            ALL_POINTS.add(m.group(1))
            ALL_POINTS.add(m.group(2))
            ALL_POINTS.add(m.group(3))


def main():
    q = deque()
    for val, rules in UNKNOWNS.items():
        for rule in rules:
            q.append((val, rule))

    while len(q):
        cur_unknown, cur_rule = q.popleft()
        dependencies = []
        if cur_rule[0] == "offset":
            dependencies.append(cur_rule[1])
        elif cur_rule[0] == "between":
            dependencies.append(cur_rule[1])
            dependencies.append(cur_rule[2])

        if all(d in COORDINATES.keys() for d in dependencies):
            if cur_rule[0] == "offset":
                offset_coordinates = COORDINATES[cur_rule[1]]
                COORDINATES[cur_unknown] = (
                    (offset_coordinates[0] + cur_rule[2]),
                    (offset_coordinates[1] + cur_rule[3])
                )
            elif cur_rule[0] == "between":
                first_coords = COORDINATES[cur_rule[1]]
                second_coords = COORDINATES[cur_rule[2]]
                COORDINATES[cur_unknown] = (
                    int((first_coords[0] + second_coords[0]) / 2),
                    int((first_coords[1] + second_coords[1]) / 2),
                )
            if cur_unknown == "SHOVEL":
                break
        else:
            q.append((cur_unknown, cur_rule))
    print(COORDINATES["SHOVEL"])


def main2():
    points = {
        key: (Real(f"x_{key}"), Real(f"y_{key}"))
        for key in ALL_POINTS
    }
    solver = Solver()

    for key, (x, y) in COORDINATES.items():
        solver.add(points[key][0] == x)
        solver.add(points[key][1] == y)

    for key, rules in UNKNOWNS.items():
        for rule in rules:
            if rule[0] == "offset":
                solver.add(points[key][0] == points[rule[1]][0] + rule[2])
                solver.add(points[key][1] == points[rule[1]][1] + rule[3])
            elif rule[0] == "between":
                solver.add(points[key][0] * 2 == (points[rule[1]][0] + points[rule[2]][0]))
                solver.add(points[key][1] * 2 == (points[rule[1]][1] + points[rule[2]][1]))

    if solver.check() == sat:
        model = solver.model()

        x = model.eval(points["X"][0])
        y = model.eval(points["X"][1])

        print(f"{x},{y}")


if __name__ == "__main__":
    main()
    main2()
