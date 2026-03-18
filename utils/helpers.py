"""Utility helpers for parsing graph inputs and formatting outputs."""

from typing import Dict, List, Tuple


def parse_nodes(text: str) -> List[str]:
    """Parse a comma-separated list of node labels."""
    nodes = [n.strip() for n in text.split(",") if n.strip()]
    return nodes


def parse_edges(text: str) -> List[Tuple[str, str, float]]:
    """Parse edge lines of the form: SOURCE TARGET WEIGHT.

    Example:
        A B 3
        B C 1.5
    """

    edges = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        src = parts[0]
        dst = parts[1]
        try:
            weight = float(parts[2]) if len(parts) > 2 else 1.0
        except ValueError:
            weight = 1.0
        edges.append((src, dst, weight))
    return edges


def parse_heuristics(text: str) -> Dict[str, float]:
    """Parse heuristic lines of the form: NODE VALUE."""

    h: Dict[str, float] = {}
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        node = parts[0]
        try:
            val = float(parts[1])
        except ValueError:
            val = 0.0
        h[node] = val
    return h


def format_path(path: List[str]) -> str:
    """Format a path as a string like A -> B -> C."""
    return " → ".join(path)
