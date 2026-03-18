"""Iterative Deepening Search (IDS) implementation for graphs."""

from typing import Dict, List, Optional, Tuple


def ids_search(
    graph,
    start: str,
    goal: str,
    max_depth: int = 20,
):
    """Iterative deepening search: runs DFS with increasing depth limits."""

    if start not in graph.adj or goal not in graph.adj:
        yield None, 0.0, [], []
        return

    explored: List[str] = []

    def dls(node: str, depth: int, parents: Dict[str, Optional[str]]) -> Optional[List[str]]:
        """Depth-limited search helper."""
        explored.append(node)
        if node == goal:
            # Found goal, reconstruct path:
            path = []
            current = goal
            while current is not None:
                path.append(current)
                current = parents.get(current)
            path.reverse()
            return path

        if depth == 0:
            return None

        for neighbor, _weight in graph.neighbors(node):
            if neighbor not in parents:
                parents[neighbor] = node
                found = dls(neighbor, depth - 1, parents)
                if found:
                    return found

        return None

    for depth in range(max_depth + 1):
        parents: Dict[str, Optional[str]] = {start: None}
        path = dls(start, depth, parents)
        if path:
            cost = 0.0
            for i in range(len(path) - 1):
                c = graph.edge_cost(path[i], path[i + 1])
                if c is not None:
                    cost += c
            yield path, cost, explored, []  # no frontier for IDS
            return
        yield None, 0.0, explored.copy(), []

    yield None, 0.0, explored, []
