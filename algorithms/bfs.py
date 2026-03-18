"""Breadth-First Search (BFS) implementation for graphs."""

from collections import deque
from typing import Dict, List, Optional, Tuple


def bfs_search(
    graph,
    start: str,
    goal: str,
):
    """Perform BFS on a graph and yield intermediate states.

    Yields:
        (path, cost, explored, frontier): At each step, path is None until goal found.
    """

    if start not in graph.adj or goal not in graph.adj:
        yield None, 0.0, [], []
        return

    queue = deque([start])
    parents: Dict[str, Optional[str]] = {start: None}
    explored: List[str] = []
    visited = set([start])

    while queue:
        node = queue.popleft()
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
            yield path, cost, explored, list(queue)
            return

        for neighbor, _weight in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

        yield None, 0.0, explored.copy(), list(queue)
