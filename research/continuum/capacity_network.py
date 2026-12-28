"""Finite resource allocation research, not physical or operational approval."""

from collections import deque

from continuum import quantity

MAX_NODES_PER_SIDE = 16


def deliverable(demand: tuple[int, ...], capacity: tuple[int, ...],
                links: tuple[tuple[int, ...], ...]) -> int:
    """Maximum abstract units deliverable in one common accounting interval.

    All quantities must use the same exact unit; link capacities are distinct
    allocations, not duplicated physical resources. Independent validation of
    topology, units, rates, time horizons and shared failure domains is required.
    """
    if type(demand) is not tuple or type(capacity) is not tuple:
        raise ValueError("expected tuples")
    n, m = len(demand), len(capacity)
    if not 1 <= n <= MAX_NODES_PER_SIDE or not 1 <= m <= MAX_NODES_PER_SIDE:
        raise ValueError("unsupported network size")
    if type(links) is not tuple or len(links) != n:
        raise ValueError("invalid topology")
    if any(type(row) is not tuple or len(row) != m for row in links):
        raise ValueError("invalid link matrix")
    demand = tuple(map(quantity, demand))
    capacity = tuple(map(quantity, capacity))
    links = tuple(tuple(map(quantity, row)) for row in links)
    size = n + m + 2
    source, target = 0, size - 1
    residual = [[0] * size for _ in range(size)]
    for i, value in enumerate(demand, 1):
        residual[source][i] = value
    for i, row in enumerate(links, 1):
        for j, value in enumerate(row, n + 1):
            residual[i][j] = value
    for j, value in enumerate(capacity, n + 1):
        residual[j][target] = value
    total = 0
    while True:
        parent = [-1] * size
        parent[source] = source
        queue = deque([source])
        while queue and parent[target] == -1:
            node = queue.popleft()
            for neighbor, value in enumerate(residual[node]):
                if value > 0 and parent[neighbor] == -1:
                    parent[neighbor] = node
                    queue.append(neighbor)
        if parent[target] == -1:
            return total
        cursor = target
        path = []
        while cursor != source:
            prev = parent[cursor]
            path.append((prev, cursor))
            cursor = prev
        amount = min(residual[u][v] for u, v in path)
        for u, v in path:
            residual[u][v] -= amount
            residual[v][u] += amount
        total += amount


def sink_outage_report(demand: tuple[int, ...], capacity: tuple[int, ...],
                       links: tuple[tuple[int, ...], ...]) -> dict:
    """Baseline and loss of each individual sink, with no deployment verdict."""
    base = deliverable(demand, capacity, links)
    needed = sum(demand)
    remaining = tuple(
        deliverable(demand, capacity[:i] + (0,) + capacity[i + 1:], links)
        for i in range(len(capacity))
    )
    return {
        "demand": needed,
        "baseline": base,
        "single_sink_outages": remaining,
        "bounded_n_minus_one": base == needed and all(x == needed for x in remaining),
        "deployment_authorized": False,
    }
