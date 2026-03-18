"""A* (A-Star) search implementation for graphs."""

import heapq
from typing import Dict, List, Optional, Tuple


def astar_search(
    graph,
    start: str,
    goal: str,
    heuristics: Optional[Dict[str, float]] = None,
):
    """Perform A* search and yield intermediate states."""

    if start not in graph.adj or goal not in graph.adj:
        yield None, 0.0, [], []
        return

    heuristics = heuristics or {}

    def heuristic(node: str) -> float:
        return heuristics.get(node, 0.0)

    # (f = g + h, g_cost, node)
    frontier: List[Tuple[float, float, str]] = [(heuristic(start), 0.0, start)]
    parents: Dict[str, Optional[str]] = {start: None}
    g_costs: Dict[str, float] = {start: 0.0}
    explored: List[str] = []

    while frontier:
        f, g, node = heapq.heappop(frontier)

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
            yield path, g, explored, [(fs, gs, n) for fs, gs, n in frontier]
            return

        for neighbor, weight in graph.neighbors(node):
            tentative_g = g + weight
            if neighbor not in g_costs or tentative_g < g_costs[neighbor]:
                g_costs[neighbor] = tentative_g
                parents[neighbor] = node
                f_score = tentative_g + heuristic(neighbor)
                heapq.heappush(frontier, (f_score, tentative_g, neighbor))

        yield None, 0.0, explored.copy(), [(fs, gs, n) for fs, gs, n in frontier]

    yield None, 0.0, explored, []
