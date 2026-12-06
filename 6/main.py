import os
import numpy as np
from math import sqrt, ceil
from collections import defaultdict

dirname = os.path.dirname(__file__)
filename = os.path.join(dirname, "input.txt")

CONNECTIONS = set()
NODES = set()
with open(filename) as f:
    for line in f.readlines():
        parent, children = line.strip().split("-")
        NODES.add(int(parent))
        for child in children.split(","):
            nodes = (int(parent), int(child))
            CONNECTIONS.add((min(nodes), max(nodes)))
            NODES.add(int(child))


def count_connections(node, connections):
    total = 0
    for connection in connections:
        if connection[0] == node or connection[1] == node:
            total += 1
    return total


def main():
    removable_connections = set(a for a in CONNECTIONS)
    removable_nodes = set(n for n in NODES)

    while len(removable_nodes) > 1:
        edge_nodes = set()
        for n in NODES:
            val = count_connections(n, removable_connections)
            if val < 4:
                edge_nodes.add(n)
        removable_nodes = removable_nodes.difference(edge_nodes)
        removable_connections = set(
            c for c in removable_connections
            if c[0] in removable_nodes and c[1] in removable_nodes
        )

    print(removable_nodes)


def get_loop_indexes(side_len):
    yield from (
        [(x, 0) for x in range(1, side_len)]
        + [(side_len - 1, y) for y in range(1, side_len)]
        + [(side_len - 1 - x, side_len - 1) for x in range(1, side_len)]
        + [(0, side_len - 1 - y) for y in range(1, side_len - 1)]
    )


def main2():
    grid_size = ceil(sqrt(len(NODES)))
    grid = [
        [0 for _ in range(grid_size)] for _ in range(grid_size)
    ]

    layers = []
    removable_connections = set(a for a in CONNECTIONS)
    removable_nodes = set(n for n in NODES)

    while len(removable_nodes) > 1:
        corner_nodes = set()
        edge_nodes = set()
        for n in NODES:
            val = count_connections(n, removable_connections)
            if val == 3:
                edge_nodes.add(n)
            if val == 2:
                corner_nodes.add(n)

        layers.append((corner_nodes, edge_nodes))

        removable_nodes = removable_nodes.difference(edge_nodes).difference(corner_nodes)
        removable_connections = set(
            c for c in removable_connections
            if c[0] in removable_nodes and c[1] in removable_nodes
        )

    connections_dict = defaultdict(list)
    for edge_a, edge_b in CONNECTIONS:
        connections_dict[edge_a].append(edge_b)
        connections_dict[edge_b].append(edge_a)

    outer_layer = layers[0]
    outer_layer_corners, outer_layer_edges = outer_layer
    grid[0][0] = list(outer_layer_corners)[0]

    covered_nodes = set([grid[0][0]])
    prev_node = grid[0][0]
    for x, y in get_loop_indexes(grid_size):
        next_node = [
            n for n in connections_dict[prev_node]
            if (n in outer_layer_edges or n in outer_layer_corners)
            and n not in covered_nodes
        ][0]
        grid[y][x] = next_node
        covered_nodes.add(next_node)
        prev_node = next_node

    for depth, (layer_corners, layer_edges) in enumerate(layers[1:], start=1):
        top_left_outer = grid[depth-1][depth-1]

        top_left_outer_neighbors = [
            n1
            for n2 in connections_dict[top_left_outer]
            for n1 in connections_dict[n2]
        ]

        start_node = next(
            n for n in top_left_outer_neighbors
            if n in layer_corners
        )

        grid[depth][depth] = start_node

        covered_nodes = {start_node}
        prev_node = start_node

        outer_top_neighbor = grid[depth-1][depth+1]
        first_node = next(
            n for n in connections_dict[start_node]
            if n in layer_edges
            and outer_top_neighbor in connections_dict[n]
        )

        for i, (dx, dy) in enumerate(
            get_loop_indexes(grid_size - 2*depth)
        ):
            x, y = depth + dx, depth + dy

            if i == 0:
                next_node = first_node
            else:
                next_node = next(
                    n for n in connections_dict[prev_node]
                    if (n in layer_edges or n in layer_corners)
                    and n not in covered_nodes
                )

            grid[y][x] = next_node
            covered_nodes.add(next_node)
            prev_node = next_node

    flat_list = [x for row in grid for x in row]
    for n in NODES:
        if n not in flat_list:
            grid[grid_size//2][grid_size//2] = n
            break

    COORDINATES = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    id_positions = {
        node: (x, y)
        for y, row in enumerate(grid)
        for x, node in enumerate(row)
        if node != 0
    }

    for node in (1, 2, 3):
        x, y = id_positions[node]
        print(node, (x, y))

        p = np.array([id_positions[i] for i in COORDINATES])
    q = np.array(list(COORDINATES.values()))

    p_center = p.mean(axis=0)
    q_center = q.mean(axis=0)

    U, _, Vt = np.linalg.svd(
        (p - p_center).T @ (q - q_center)
    )

    R = U @ Vt

    if np.linalg.det(R) < 0:
        U[:, -1] *= -1
        R = U @ Vt

    t = q_center - p_center @ R

    x, y = id_positions[2026]
    result = np.array([x, y]) @ R + t

    print(np.round(result).astype(int))


if __name__ == "__main__":
    main()
    main2()
