import os

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, 'input.txt')


DAMAGED_TRACES = set()
OBSTRUCTIONS = set()
KNOWN_TRACES = {}
GRID_SIZE = ()

TRACES_CONNECTIONS = {
    "|": [(0, -1), (0, 1)],
    "-": [(-1, 0), (1, 0)],
    "F": [(0, 1), (1, 0)],
    "7": [(0, 1), (-1, 0)],
    "L": [(0, -1), (1, 0)],
    "J": [(0, -1), (-1, 0)],
}

TRACES_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


with open(filename) as f:
    for y, row in enumerate(f.readlines()):
        for x, trace in enumerate(row.strip()):
            if trace == ".":
                DAMAGED_TRACES.add((x, y))
            elif trace == "#":
                OBSTRUCTIONS.add((x, y))
            else:
                KNOWN_TRACES[(x, y)] = trace
    GRID_SIZE = (x, y)


def is_out_of_bounds(x, y):
    return x < 0 or x > GRID_SIZE[0] or y < 0 or y > GRID_SIZE[1]


def get_possible_traces(x, y, known_traces):
    possible_traces = []
    for possible_trace, trace_connections in TRACES_CONNECTIONS.items():
        if any(
            (x + dx, y + dy) in OBSTRUCTIONS or is_out_of_bounds(x + dx, y + dy)
            for dx, dy in trace_connections
        ):
            continue

        adjacent_connections = [
                (x + dx, y + dy) for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)] if (x + dx, y + dy) in known_traces
            ]
        valid = True
        for adjacent_pos in adjacent_connections:
            # If adjacent connection doesnt connect to current field
            if not any((adjacent_pos[0] + dx, adjacent_pos[1] + dy) == (x, y) for dx, dy in TRACES_CONNECTIONS[known_traces[adjacent_pos]]):
                # if we connect to it, we're invalid
                if any((x + dx, y + dy) == adjacent_pos for dx, dy in TRACES_CONNECTIONS[possible_trace]):
                    valid = False
                    break
            # Else if we connect to current field, we need to connect too
            else:
                if not any((x + dx, y + dy) == adjacent_pos for dx, dy in TRACES_CONNECTIONS[possible_trace]):
                    valid = False
                    break

        if valid:
            possible_traces.append(possible_trace)

    return possible_traces


def main():
    damaged_traces = DAMAGED_TRACES
    known_traces = KNOWN_TRACES

    while True:
        new_damaged_traces = set()
        for x, y in damaged_traces:
            possible_traces = get_possible_traces(x, y, known_traces)
            if len(possible_traces) == 1:
                known_traces[(x, y)] = possible_traces[0]
            else:
                new_damaged_traces.add((x, y))
        if new_damaged_traces == damaged_traces:
            break
        damaged_traces = new_damaged_traces

    for y in range(GRID_SIZE[0] + 1):
        row = ""
        for x in range(GRID_SIZE[1] + 1):
            if (x, y) in OBSTRUCTIONS:
                row += "#"
            elif (x, y) in damaged_traces:
                row += "."
            else:
                row += known_traces[(x, y)]
        print(row)

    # total = 0
    # for (x, y), trace in known_traces.items():
    #     total += (1 + y + x*1000) * TRACES_COSTS[trace]
    # print(total)


def main2():
    pass


if __name__ == "__main__":
    main()
    main2()
