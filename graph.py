"""Graph representation and helper functions.

This module provides a simple adjacency-list graph structure with
weighted directed edges. It is designed to be easy to understand and
use for classic graph search algorithms.

The graph is stored as a dict mapping each node to a list of (neighbor, weight).
"""

from typing import Dict, List, Tuple, Optional


class Graph:
    """A simple directed graph with weighted edges."""

    def __init__(self):
        # adjacency list: node -> list of (neighbor, weight)
        self.adj: Dict[str, List[Tuple[str, float]]] = {}

    def add_node(self, node: str) -> None:
        """Add a node to the graph. Has no effect if the node already exists."""
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, source: str, target: str, weight: float = 1.0) -> None:
        """Add a directed edge from source to target with a given weight."""
        self.add_node(source)
        self.add_node(target)
        self.adj[source].append((target, weight))

    def neighbors(self, node: str) -> List[Tuple[str, float]]:
        """Return neighbors of a node as (neighbor, weight) pairs."""
        return self.adj.get(node, [])

    def nodes(self) -> List[str]:
        """Return a list of all nodes in the graph."""
        return list(self.adj.keys())

    def edge_cost(self, from_node: str, to_node: str) -> Optional[float]:
        """Return the weight of the edge from from_node to to_node, or None if missing."""
        for nbr, w in self.neighbors(from_node):
            if nbr == to_node:
                return w
        return None
