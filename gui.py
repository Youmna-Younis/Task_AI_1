"""Graph search GUI application using Tkinter.

This module provides a simple graphical interface for building a graph,
choosing a search algorithm, running the search, and visualizing results.

The GUI is designed to be beginner-friendly, with clear labels and a clean
dark theme.
"""

import time
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Optional

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from graph import Graph
from visualization import draw_graph
from utils.helpers import (
    format_path,
    parse_edges,
    parse_heuristics,
    parse_nodes,
)

from algorithms.bfs import bfs_search
from algorithms.dfs import dfs_search
from algorithms.ids import ids_search
from algorithms.ucs import ucs_search
from algorithms.greedy import greedy_search
from algorithms.astar import astar_search


# UI colors
BG = "#ffffff"
FG = "#000000"
BUTTON_BG = "#00AA00"
BUTTON_FG = "#ffffff"
ENTRY_BG = "#ffffff"
ENTRY_FG = "#000000"


class GraphSearchApp:
    """Tkinter app that allows graph input, algorithm selection, and visualization."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Graph Search Visualizer")
        self.root.configure(bg=BG)
        self.root.geometry("1100x700")

        self.graph = Graph()
        self.heuristics = {}
        self.figure = Figure(figsize=(6, 5), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas: Optional[FigureCanvasTkAgg] = None

        self._build_ui()

    def _build_ui(self):
        """Create UI layout and widgets."""
        container = tk.Frame(self.root, bg=BG)
        container.pack(fill="both", expand=True, padx=12, pady=12)

        # Left side: inputs and controls
        left_frame = tk.Frame(container, bg=BG)
        left_frame.pack(side="left", fill="y", padx=(0, 12))

        # Right side: visualization and output
        right_frame = tk.Frame(container, bg=BG)
        right_frame.pack(side="right", fill="both", expand=True)

        # Input fields
        self._create_input_section(left_frame)

        # Output section (text)
        self._create_output_section(left_frame)

        # Visualization canvas
        self._create_visualization_section(right_frame)

    def _create_input_section(self, parent: tk.Frame):
        """Create input fields and control buttons."""
        section = tk.LabelFrame(parent, text="Graph Input", bg=BG, fg=FG)
        section.pack(fill="x", pady=(0, 12))

        # Nodes
        tk.Label(section, text="Nodes (comma separated):", bg=BG, fg=FG).pack(anchor="w", padx=8, pady=(8, 2))
        self.nodes_entry = tk.Entry(section, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=FG)
        self.nodes_entry.pack(fill="x", padx=8)
        self.nodes_entry.insert(0, "A, B, C, D")

        # Edges
        tk.Label(section, text="Edges (one per line: SOURCE TARGET WEIGHT):", bg=BG, fg=FG).pack(
            anchor="w", padx=8, pady=(8, 2)
        )
        self.edges_text = tk.Text(section, height=6, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=FG)
        self.edges_text.pack(fill="x", padx=8)
        self.edges_text.insert("1.0", "A B 4\nA C 2\nB D 5\nC D 2\n")

        # Heuristics
        tk.Label(section, text="Heuristics (node value):", bg=BG, fg=FG).pack(
            anchor="w", padx=8, pady=(8, 2)
        )
        self.heuristic_text = tk.Text(section, height=4, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=FG)
        self.heuristic_text.pack(fill="x", padx=8)
        self.heuristic_text.insert("1.0", "A 7\nB 3\nC 2\nD 0\n")

        # Start / Goal
        row = tk.Frame(section, bg=BG)
        row.pack(fill="x", padx=8, pady=(8, 0))
        tk.Label(row, text="Start:", bg=BG, fg=FG).grid(row=0, column=0, sticky="w")
        self.start_entry = tk.Entry(row, width=10, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=FG)
        self.start_entry.grid(row=0, column=1, padx=(4, 0))
        self.start_entry.insert(0, "A")

        tk.Label(row, text="Goal:", bg=BG, fg=FG).grid(row=0, column=2, sticky="w", padx=(12, 0))
        self.goal_entry = tk.Entry(row, width=10, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=FG)
        self.goal_entry.grid(row=0, column=3, padx=(4, 0))
        self.goal_entry.insert(0, "D")

        # Algorithm selection
        tk.Label(section, text="Algorithm:", bg=BG, fg=FG).pack(anchor="w", padx=8, pady=(12, 2))
        self.algo_var = tk.StringVar(value="BFS")
        algorithms = ["BFS", "DFS", "IDS", "UCS", "Greedy", "A*"]
        self.algo_dropdown = ttk.Combobox(section, values=algorithms, textvariable=self.algo_var, state="readonly")
        self.algo_dropdown.pack(fill="x", padx=8, pady=(0, 8))

        # Buttons
        button_frame = tk.Frame(section, bg=BG)
        button_frame.pack(fill="x", padx=8, pady=(4, 8))

        self.build_button = tk.Button(
            button_frame,
            text="Build Graph",
            bg=BUTTON_BG,
            fg=BUTTON_FG,
            command=self.build_graph,
        )
        self.build_button.pack(side="left", expand=True, fill="x", padx=(0, 4))

        self.run_button = tk.Button(
            button_frame,
            text="Run Search",
            bg=BUTTON_BG,
            fg=BUTTON_FG,
            command=self.run_search,
        )
        self.run_button.pack(side="left", expand=True, fill="x", padx=4)

        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            bg="#FF0000",
            fg=BUTTON_FG,
            command=self.reset_all,
        )
        self.reset_button.pack(side="left", expand=True, fill="x", padx=(4, 0))

    def _create_output_section(self, parent: tk.Frame):
        """Create a text area for showing output results."""
        section = tk.LabelFrame(parent, text="Results", bg=BG, fg=FG)
        section.pack(fill="both", expand=True)

        self.output_text = tk.Text(section, height=12, bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=FG)
        self.output_text.pack(fill="both", expand=True, padx=8, pady=8)
        self.output_text.configure(state="disabled")

    def _create_visualization_section(self, parent: tk.Frame):
        """Create the matplotlib canvas for graph visualization."""
        section = tk.LabelFrame(parent, text="Visualization", bg=BG, fg=FG)
        section.pack(fill="both", expand=True)

        self.canvas = FigureCanvasTkAgg(self.figure, master=section)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        self.figure.tight_layout()

    def build_graph(self):
        """Parse input fields and build the graph object."""
        nodes_text = self.nodes_entry.get().strip()
        edge_text = self.edges_text.get("1.0", "end").strip()
        heur_text = self.heuristic_text.get("1.0", "end").strip()

        nodes = parse_nodes(nodes_text)
        edges = parse_edges(edge_text)
        heuristics = parse_heuristics(heur_text)

        self.graph = Graph()
        for n in nodes:
            self.graph.add_node(n)
        for src, dst, w in edges:
            self.graph.add_edge(src, dst, w)
        self.heuristics = heuristics

        self._write_output("Graph built successfully.\n")
        self._draw_current_graph()

    def run_search(self):
        """Run the selected algorithm and display the results."""
        start = self.start_entry.get().strip()
        goal = self.goal_entry.get().strip()

        if not start or not goal:
            messagebox.showwarning("Input required", "Please enter both start and goal nodes.")
            return

        if start not in self.graph.adj or goal not in self.graph.adj:
            messagebox.showerror(
                "Invalid nodes", "Start or goal node is not present in the current graph."
            )
            return

        algorithm = self.algo_var.get()
        search_fn = {
            "BFS": bfs_search,
            "DFS": dfs_search,
            "IDS": ids_search,
            "UCS": ucs_search,
            "Greedy": greedy_search,
            "A*": astar_search,
        }.get(algorithm)

        if search_fn is None:
            messagebox.showerror("Error", "Unknown algorithm selected.")
            return

        self.search_gen = search_fn(self.graph, start, goal, heuristics=self.heuristics) if algorithm in ["Greedy", "A*"] else search_fn(self.graph, start, goal, max_depth=20) if algorithm == "IDS" else search_fn(self.graph, start, goal)
        self.start_time = time.time()
        self._run_next_step()

    def _run_next_step(self):
        """Run the next step of the search animation."""
        try:
            path, cost, explored, frontier = next(self.search_gen)
            duration = time.time() - self.start_time
            self._display_results(path, cost, explored, duration, frontier)
            self._draw_current_graph(path=path, explored=explored, start=self.start_entry.get().strip(), goal=self.goal_entry.get().strip())
            if path is None:
                # Continue animation
                self.root.after(200, self._run_next_step)  # 200ms delay for faster animation
            else:
                # Finished
                pass
        except StopIteration:
            # No path found
            duration = time.time() - self.start_time
            self._display_results(None, 0.0, [], duration, [])

    def reset_all(self):
        """Clear the graph and reset UI fields."""
        self.graph = Graph()
        self.heuristics = {}
        self.nodes_entry.delete(0, "end")
        self.edges_text.delete("1.0", "end")
        self.heuristic_text.delete("1.0", "end")
        self.start_entry.delete(0, "end")
        self.goal_entry.delete(0, "end")
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.configure(state="disabled")
        self._draw_current_graph()

    def _display_results(
        self,
        path,
        cost: float,
        explored: List[str],
        duration: float,
        frontier: List,
    ):
        """Write result information to the output text box."""
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")

        if path:
            self.output_text.insert("end", f"Path: {format_path(path)}\n")
            self.output_text.insert("end", f"Cost: {cost}\n")
            self.output_text.insert(
                "end", f"Explored ({len(explored)} nodes): {', '.join(explored)}\n"
            )
            self.output_text.insert("end", f"Frontier: {self._format_frontier(frontier)}\n")
        else:
            self.output_text.insert("end", "Searching...\n")
            self.output_text.insert(
                "end", f"Explored ({len(explored)} nodes): {', '.join(explored)}\n"
            )
            self.output_text.insert("end", f"Frontier: {self._format_frontier(frontier)}\n")

        self.output_text.insert("end", f"Execution time: {duration:.4f} seconds\n")
        self.output_text.configure(state="disabled")

    def _draw_current_graph(
        self,
        path: Optional[List[str]] = None,
        explored: Optional[List[str]] = None,
        start: Optional[str] = None,
        goal: Optional[str] = None,
    ):
        """Draw the current graph state into the matplotlib figure."""
        self.ax = draw_graph(
            self.graph,
            path=path,
            explored=explored,
            start=start,
            goal=goal,
            ax=self.ax,
        )
        self.canvas.draw()

    def _write_output(self, message: str):
        """Append a message to the output area."""
        self.output_text.configure(state="normal")
        self.output_text.insert("end", message)
        self.output_text.configure(state="disabled")

    def _format_frontier(self, frontier):
        """Format the frontier list for display."""
        if not frontier:
            return "[]"
        if isinstance(frontier[0], str):
            return ', '.join(frontier)
        elif isinstance(frontier[0], tuple):
            if len(frontier[0]) == 2:
                return ', '.join(f"{node}({val:.1f})" for val, node in frontier)
            elif len(frontier[0]) == 3:
                return ', '.join(f"{node}({f:.1f})" for f, g, node in frontier)
        return str(frontier)

    def run(self):
        self.root.mainloop()
