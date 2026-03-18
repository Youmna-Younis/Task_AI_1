"""Uniform Cost Search (UCS) implementation for graphs."""

import heapq
from typing import Dict, List, Optional, Tuple


def ucs_search(
    graph,
    start: str,
    goal: str,
):
    """Perform Uniform Cost Search and yield intermediate states."""

    if start not in graph.adj or goal not in graph.adj:
        yield None, 0.0, [], []
        return

    # (cost_so_far, node)
    frontier: List[Tuple[float, str]] = [(0.0, start)]
    parents: Dict[str, Optional[str]] = {start: None}
    costs: Dict[str, float] = {start: 0.0}
    explored: List[str] = []

    while frontier:
        cost, node = heapq.heappop(frontier)

        if node in explored:
            continue
        explored.append(node)

        if node == goal:
            # Reconstruct path
            path = []
            current = goal
            while current is not None:
                path.append(current)
                current = parents[current]
            path.reverse()
            yield path, cost, explored, [(c, n) for c, n in frontier]
            return

        for neighbor, weight in graph.neighbors(node):
            new_cost = cost + weight
            if neighbor not in costs or new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node
                heapq.heappush(frontier, (new_cost, neighbor))

        yield None, 0.0, explored.copy(), [(c, n) for c, n in frontier]

    yield None, 0.0, explored, []
