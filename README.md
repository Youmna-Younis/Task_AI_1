# Graph Search Visualizer

A beginner-friendly Python application that lets you build a graph, run classic search algorithms, and visualize the results.

## Features

- Supports **BFS**, **DFS**, **Iterative Deepening Search (IDS)**, **Uniform Cost Search (UCS)**, **Greedy Best-First Search**, and **A***
- Graph input via a simple text-based form
- Interactive visualization using **NetworkX** + **Matplotlib**
- Dark-themed GUI built with **Tkinter**
- Shows path, cost, explored nodes, and execution time

## Project Structure

```
project/
├── algorithms/
│   ├── astar.py
│   ├── bfs.py
│   ├── dfs.py
│   ├── greedy.py
│   ├── ids.py
│   └── ucs.py
├── utils/
│   └── helpers.py
├── graph.py
├── gui.py
├── main.py
├── visualization.py
└── requirements.txt
```

## Installation

1. Make sure you have Python 3.8+ installed.
2. Install required packages:

```bash
pip install -r requirements.txt
```

> Note: `tkinter` is part of the Python standard library on most systems. If you see an error about `tkinter`, make sure it is installed for your Python distribution.

## Running the project

From the project folder, run:

```bash
python main.py
```

## Sample Graph Input

### Nodes
```
A, B, C, D
```

### Edges
```
A B 4
A C 2
B D 5
C D 2
```

### Heuristics (for Greedy / A*)
```
A 7
B 3
C 2
D 0
```

### Start / Goal
Start: `A`
Goal: `D`

---

When you click **Build Graph**, the graph is created and drawn. Then select an algorithm and click **Run Search** to see the path and visualization.
