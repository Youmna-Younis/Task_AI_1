"""Visualization helpers using NetworkX and Matplotlib."""

from typing import Dict, List, Optional

import matplotlib.pyplot as plt
import networkx as nx


def draw_graph(
    graph,
    path: Optional[List[str]] = None,
    explored: Optional[List[str]] = None,
    start: Optional[str] = None,
    goal: Optional[str] = None,
    ax=None,
):
    """Draw the graph with node/edge highlighting.

    Args:
        graph: Instance of Graph from graph.py.
        path: List of nodes representing the final path.
        explored: List of nodes that were explored during search.
        start: Start node label.
        goal: Goal node label.
        ax: Matplotlib axes to draw on (if None, a new figure is created).
    """

    if ax is None:
        _, ax = plt.subplots(figsize=(6, 5))

    ax.clear()

    # Build a networkx directed graph
    nx_graph = nx.DiGraph()
    for node in graph.nodes():
        nx_graph.add_node(node)
    for u in graph.nodes():
        for v, w in graph.neighbors(u):
            nx_graph.add_edge(u, v, weight=w)

    # Choose layout (auto layout based on spring algorithm)
    pos = nx.spring_layout(nx_graph, seed=42)

    # Determine node colors
    node_colors = []
    for n in nx_graph.nodes():
        if n == start:
            node_colors.append("#0000ff")  # blue
        elif n == goal:
            node_colors.append("#ff0000")  # red
        elif path and n in path:
            node_colors.append("#00ff00")  # green
        elif explored and n in explored:
            node_colors.append("#ffff00")  # yellow
        else:
            node_colors.append("#cccccc")  # light gray

    # Edge colors and labels
    edge_colors = []
    for u, v in nx_graph.edges():
        if path and u in path and v in path:
            # highlight edges that are part of the path
            u_idx = path.index(u) if u in path else -1
            v_idx = path.index(v) if v in path else -1
            if v_idx == u_idx + 1:
                edge_colors.append("#00ff00")
            else:
                edge_colors.append("#cccccc")
        else:
            edge_colors.append("#cccccc")

    # Draw nodes and edges
    nx.draw_networkx_nodes(
        nx_graph,
        pos,
        node_color=node_colors,
        node_size=650,
        ax=ax,
        edgecolors="#222222",
        linewidths=1.0,
    )
    nx.draw_networkx_edges(
        nx_graph,
        pos,
        edge_color=edge_colors,
        arrows=True,
        arrowstyle="-|>",
        arrowsize=12,
        ax=ax,
    )

    # Draw labels for nodes and edge weights
    nx.draw_networkx_labels(nx_graph, pos, font_color="black", ax=ax)
    edge_labels = {(u, v): f"{d['weight']}" for u, v, d in nx_graph.edges(data=True)}
    nx.draw_networkx_edge_labels(nx_graph, pos, edge_labels=edge_labels, font_size=8, ax=ax)

    ax.set_title("Graph Search Visualization")
    ax.set_axis_off()
    ax.margins(0.10)

    return ax
