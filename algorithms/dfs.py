"""Depth-First Search (DFS) implementation for graphs."""

from typing import Dict, List, Optional, Tuple


def dfs_search(
    graph,
    start: str,
    goal: str,
):
    """Perform DFS on a graph and yield intermediate states."""

    if start not in graph.adj or goal not in graph.adj:
        yield None, 0.0, [], []
        return

    stack = [start]
    parents: Dict[str, Optional[str]] = {start: None}
    explored: List[str] = []

    while stack:
        node = stack.pop()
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

            # Compute cost
            cost = 0.0
            for i in range(len(path) - 1):
                c = graph.edge_cost(path[i], path[i + 1])
                if c is not None:
                    cost += c
            yield path, cost, explored, stack.copy()
            return

        for neighbor, _weight in reversed(graph.neighbors(node)):
            if neighbor not in parents:
                parents[neighbor] = node
                stack.append(neighbor)

        yield None, 0.0, explored.copy(), stack.copy()

    yield None, 0.0, explored, []
