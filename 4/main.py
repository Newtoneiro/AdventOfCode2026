import os
from collections import deque
from math import ceil

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")


with open(filename) as f:
    INSTRUCTIONS = [l.strip() for l in f.readlines()]


def get_possibilities(prefix, alphabet):
    queue = deque([prefix])
    out = []
    while len(queue):
        cur = queue.pop()
        if "?" not in cur:
            out.append(cur)
            continue
        for l in alphabet:
            queue.append(cur.replace("?", l, 1))
    return out


def match(test, instr):
    for a, b in zip(test, instr):
        if a == b or b == "?" or a == "?":
            continue
        else:
            return False
    return True


def main():
    total = 0
    for instr in INSTRUCTIONS:
        found = False
        alphabet = set(l for l in instr if l != "?")
        if len(alphabet) == 0:
            # print("*", 1)
            total += 1
        for n in range(1, len(instr) + 1):
            if found:
                break
            pref = instr[:n]
            for possibility in get_possibilities(pref, alphabet):
                test = possibility * ceil(len(instr) / len(possibility))
                if match(test[:len(instr)], instr):
                    # print(possibility, n)
                    total += n
                    found = True
                    break
    print(total)


def interpolate(pref, next_section):
    out = ""
    for a, b in zip(pref, next_section):
        if a == "?" and b != "?":
            out += b
        else:
            out += a
    return out


def main2():
    instr = "".join(INSTRUCTIONS)
    for n in range(1, len(instr)):
        fail = False
        pref = instr[:n]
        cur_idx = n
        while cur_idx < len(instr):
            next_section = instr[cur_idx:cur_idx+n]
            if not match(pref, next_section):
                fail = True
                break
            pref = interpolate(pref, next_section)
            cur_idx += n
        if not fail:
            print(n)
            return


if __name__ == "__main__":
    main()
    main2()
