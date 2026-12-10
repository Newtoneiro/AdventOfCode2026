import os

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")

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


def is_single_loop(known_traces):
    if not known_traces:
        return False

    graph = {}

    for pos, trace in known_traces.items():
        x, y = pos
        neighbors = []

        for dx, dy in TRACES_CONNECTIONS[trace]:
            neighbor = (x + dx, y + dy)

            if neighbor not in known_traces:
                continue
            other_trace = known_traces[neighbor]
            if (-dx, -dy) in TRACES_CONNECTIONS[other_trace]:
                neighbors.append(neighbor)

        if len(neighbors) != 2:
            return False
        graph[pos] = neighbors

    # every trace belongs to the same connected component.
    start = next(iter(graph))
    visited = set()
    stack = [start]

    while stack:
        pos = stack.pop()

        if pos in visited:
            continue

        visited.add(pos)
        stack.extend(graph[pos])

    return len(visited) == len(graph)


def propagate(damaged_traces, known_traces):
    damaged_traces = damaged_traces.copy()
    known_traces = known_traces.copy()

    while True:
        changed = False

        for pos in list(damaged_traces):
            options = get_possible_traces(*pos, known_traces)

            if not options:
                return None, None

            if len(options) == 1:
                known_traces[pos] = options[0]
                damaged_traces.remove(pos)
                changed = True

        if not changed:
            break

    return damaged_traces, known_traces


def get_solution(damaged_traces, known_traces):
    damaged_traces, known_traces = propagate(
        damaged_traces, known_traces
    )

    if damaged_traces is None:
        return False, None

    if not damaged_traces:
        if is_single_loop(known_traces):
            return True, known_traces

        return False, None

    best_pos = None
    best_options = None
    for pos in damaged_traces:
        options = get_possible_traces(*pos, known_traces)

        if not options:
            return False, None

        if best_options is None or len(options) < len(best_options):
            best_pos = pos
            best_options = options

    for possible_trace in best_options:
        damaged_clone = damaged_traces - {best_pos}
        known_clone = known_traces.copy()

        known_clone[best_pos] = possible_trace

        solution_complete, solution = get_solution(
            damaged_clone, known_clone
        )

        if solution_complete:
            return True, solution

    return False, None


def main():
    damaged_traces = DAMAGED_TRACES.copy()
    known_traces = KNOWN_TRACES.copy()

    # p1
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

    total = sum(
        (1 + y + x * 1000) * TRACES_COSTS[trace]
        for (x, y), trace in known_traces.items()
    )
    print(total)

    # p2
    _, solution = get_solution(
        damaged_traces, known_traces
    )

    total = sum(
        (1 + y + x * 1000) * TRACES_COSTS[trace]
        for (x, y), trace in solution.items()
    )
    print(total)

    for y in range(GRID_SIZE[1] + 1):
        row = ""
        for x in range(GRID_SIZE[0] + 1):
            pos = (x, y)
            if pos in OBSTRUCTIONS:
                row += "#"
            else:
                row += solution[pos]
        print(row)


if __name__ == "__main__":
    main()
