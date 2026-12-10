import os
from collections import deque
from heapq import heappush, heappop

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")


MAPS = []

with open(filename) as f:
    grid = []
    starting_pos = []
    finish_pos = []
    y = 0
    for line in f.readlines() + [""]:
        line = line.strip()
        if not line:
            layer = []
            for start, finish in zip(starting_pos, finish_pos):
                chunk = []
                for row in grid:
                    chunk.append(row[start[0] - 1:finish[0] + 2])
                layer.append(chunk)
            MAPS.append(layer)

            grid = []
            starting_pos = []
            finish_pos = []
            y = 0
        else:
            row = []
            for x, ch in enumerate(line):
                if ch == "@":
                    starting_pos.append((x, y))
                    ch = "."
                elif ch == "S":
                    finish_pos.append((x, y))
                    ch = "."
                row.append(ch)
            grid.append(row)


def bfs(start, finish, grid):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        cur_pos, length = queue.popleft()
        if cur_pos == finish:
            return length

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            next_pos = (cur_pos[0] + dx, cur_pos[1] + dy)
            if next_pos not in visited and grid[next_pos[1]][next_pos[0]] == ".":
                visited.add(next_pos)
                queue.append([next_pos, length + 1])
    return None


def bfs2(starts, finishs, grids):
    queue = deque([(starts, 0)])
    visited = {starts}

    while queue:
        cur_poss, length = queue.popleft()
        if cur_poss == finishs:
            return length

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            next_poss = [p for p in cur_poss]
            for i, cur_pos in enumerate(cur_poss):
                if grids[i][cur_pos[1] + dy][cur_pos[0] + dx] == ".":
                    next_poss[i] = (cur_pos[0] + dx, cur_pos[1] + dy)
            next_poss = tuple(next_poss)

            if next_poss not in visited and next_poss != cur_poss:
                visited.add(next_poss)
                queue.append([next_poss, length + 1])
    return None


def astar(starts, finishs, grids):
    queue = []
    heappush(queue, (0, 0, starts))

    visited = {starts: 0}
    while queue:
        _, length, cur_poss = heappop(queue)
        if cur_poss == finishs:
            return length

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            next_poss = [p for p in cur_poss]
            for i, cur_pos in enumerate(cur_poss):
                if grids[i][cur_pos[1] + dy][cur_pos[0] + dx] == ".":
                    next_poss[i] = (cur_pos[0] + dx, cur_pos[1] + dy)
            next_poss = tuple(next_poss)
            new_length = length + 1

            if new_length < visited.get(next_poss, float("inf")):
                visited[next_poss] = new_length
                h = heuristic(next_poss, finishs)
                heappush(queue, (new_length + h, new_length, next_poss))

    return None


def heuristic(cur_poss, finishs):
    return max(
        abs(cur[0] - goal[0]) + abs(cur[1] - goal[1])
        for cur, goal in zip(cur_poss, finishs)
    )


def main():
    total = 1
    for layer in MAPS:
        subtotal = 0
        for grid in layer:
            subtotal += bfs((1, 1), (len(grid[0]) - 2, len(grid) - 2), grid)
        total *= subtotal
    print(total)


def main2():
    total = 1
    for layer in MAPS:
        total *= astar(
            tuple((1, 1) for _ in layer),
            tuple((len(grid[0]) - 2, len(grid) - 2) for grid in layer),
            layer
        )
    print(total)


if __name__ == "__main__":
    main()
    main2()
