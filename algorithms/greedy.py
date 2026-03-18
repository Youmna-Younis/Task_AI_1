"""Greedy Best-First Search implementation for graphs."""

import heapq
from typing import Dict, List, Optional, Tuple


def greedy_search(
    graph,
    start: str,
    goal: str,
    heuristics: Optional[Dict[str, float]] = None,
):
    """Perform Greedy Best-First Search and yield intermediate states."""

    if start not in graph.adj or goal not in graph.adj:
        yield None, 0.0, [], []
        return

    heuristics = heuristics or {}

    frontier: List[Tuple[float, str]] = []

    def heuristic(node: str) -> float:
        return heuristics.get(node, 0.0)

    heapq.heappush(frontier, (heuristic(start), start))
    parents: Dict[str, Optional[str]] = {start: None}
    explored: List[str] = []

    while frontier:
        _, node = heapq.heappop(frontier)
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

            # Compute cost (path cost using edge weights)
            cost = 0.0
            for i in range(len(path) - 1):
                c = graph.edge_cost(path[i], path[i + 1])
                if c is not None:
                    cost += c
            yield path, cost, explored, [(h, n) for h, n in frontier]
            return

        for neighbor, _weight in graph.neighbors(node):
            if neighbor not in parents:
                parents[neighbor] = node
                heapq.heappush(frontier, (heuristic(neighbor), neighbor))

        yield None, 0.0, explored.copy(), [(h, n) for h, n in frontier]

    yield None, 0.0, explored, []
