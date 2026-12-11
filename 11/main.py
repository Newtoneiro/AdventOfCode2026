import os
from collections import deque

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")


INSTRUCTIONS = []

with open(filename) as f:
    for line in f.readlines():
        line = line.strip().split("= ")[1]
        if "if" in line:
            operation, condition = (part.strip() for part in line.split("if", 1))
            condition = condition.split(" ")
            condition = (condition[1], int(condition[2]))
        else:
            operation, condition = line, None

        if "+" in operation:
            operation = ("+", int(operation.split(" ")[-1]))
        else:
            operation = ("-", int(operation.split(" ")[0]))

        INSTRUCTIONS.append((operation, condition))


def main():
    acc = 2026
    for instruction, condition in INSTRUCTIONS:
        if condition:
            sign, val = condition
            if sign == ">" and not acc > val:
                continue
            elif sign == "<" and not acc < val:
                continue
            elif sign == ">=" and not acc >= val:
                continue
            elif sign == "<=" and not acc <= val:
                continue

        op, val = instruction
        if op == "+":
            acc = acc + val
        elif op == "-":
            acc = val - acc
    print(acc)


def validate_constraint(val, constraint):
    sign, con_val = constraint
    if sign == ">" and not val > con_val:
        return False
    elif sign == "<" and not val < con_val:
        return False
    elif sign == ">=" and not val >= con_val:
        return False
    elif sign == "<=" and not val <= con_val:
        return False

    return True


def reverse_condition(condition):
    sign, val = condition
    return {
        ">": ("<=", val),
        ">=": ("<", val),
        "<": (">=", val),
        "<=": (">", val)
    }[sign]


def normalize_ranges(ranges):
    ranges.sort()
    merged = []

    for lo, hi in ranges:
        if not merged or lo > merged[-1][1] + 1:
            merged.append([lo, hi])
        else:
            merged[-1][1] = max(merged[-1][1], hi)

    return [(lo, hi) for lo, hi in merged]


def constrain_range(cur_range, condition):
    lo, hi = cur_range
    sign, val = condition

    if sign == ">":
        lo = max(lo, val + 1)
    elif sign == ">=":
        lo = max(lo, val)
    elif sign == "<":
        hi = min(hi, val - 1)
    elif sign == "<=":
        hi = min(hi, val)

    return (lo, hi) if lo <= hi else None


def inverse_range(cur_range, instruction):
    lo, hi = cur_range
    op, val = instruction

    if op == "+":
        return lo - val, hi - val

    return val - hi, val - lo


def main2():
    states = [(2026, 2026)]

    for instruction, condition in reversed(INSTRUCTIONS):
        next_states = []

        for cur_range in states:
            if condition is None:
                next_states.append(inverse_range(cur_range, instruction))
                continue

            skipped = constrain_range(
                cur_range, reverse_condition(condition)
            )

            if skipped is not None:
                next_states.append(skipped)

            executed = inverse_range(cur_range, instruction)
            executed = constrain_range(executed, condition)

            if executed is not None:
                next_states.append(executed)

        states = normalize_ranges(next_states)

    print(sum(hi - lo + 1 for lo, hi in states))


if __name__ == "__main__":
    main()
    main2()
