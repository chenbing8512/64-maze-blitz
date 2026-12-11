#!/usr/bin/env python3
"""64-Maze Blitz: batch shortest-path solver for up to 64 mazes.

Reads the single ``.in`` file found in ``/input/`` and writes the
answers to ``/output/<same-name>.out`` (one line per maze).

Input format
------------
First line: ``T`` (number of mazes, 1..64).
Each maze: a line ``R C``, then ``R`` rows of ``C`` characters:
``.`` open, ``#`` wall, ``S`` start, ``E`` end (exactly one each).

Output: ``T`` lines, the shortest S -> E path length per maze
(4-directional moves, 1 step each), or ``-1`` if unreachable.

Algorithm: BFS with ``collections.deque`` per maze, stopping as
soon as ``E`` is reached. For speed the maze is kept as one flat
1-D list and neighbours are found with index arithmetic (no
coordinate tuples, dicts or sets); ``S``/``E`` are recorded while
reading, and distances live in a plain list (``-1`` = unvisited).
Only the Python standard library is used; no network access.
"""

import os
from collections import deque


def shortest_path(grid, rows, cols, start, end):
    """BFS distance from start to end on a flat grid, -1 if unreachable."""
    dist = [-1] * (rows * cols)
    dist[start] = 0
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        if cur == end:
            break
        nxt = dist[cur] + 1
        r, c = divmod(cur, cols)
        # Up: one row above, same column (index arithmetic, no tuples).
        if r > 0:
            nb = cur - cols
            if grid[nb] != "#" and dist[nb] == -1:
                dist[nb] = nxt
                queue.append(nb)
        # Down: one row below, same column.
        if r + 1 < rows:
            nb = cur + cols
            if grid[nb] != "#" and dist[nb] == -1:
                dist[nb] = nxt
                queue.append(nb)
        # Left: same row, one column back.
        if c > 0:
            nb = cur - 1
            if grid[nb] != "#" and dist[nb] == -1:
                dist[nb] = nxt
                queue.append(nb)
        # Right: same row, one column forward.
        if c + 1 < cols:
            nb = cur + 1
            if grid[nb] != "#" and dist[nb] == -1:
                dist[nb] = nxt
                queue.append(nb)
    return dist[end]


def solve_text(text):
    """Parse the whole input text and return the answer lines."""
    lines = text.splitlines()
    pos = 0
    total = int(lines[pos].strip())
    pos += 1
    answers = []
    for _ in range(total):
        # Skip any blank separator lines between mazes.
        while pos < len(lines) and not lines[pos].strip():
            pos += 1
        rows, cols = map(int, lines[pos].split())
        pos += 1
        grid = []
        start = end = -1
        for r in range(rows):
            row = lines[pos].rstrip("\n")
            pos += 1
            base = r * cols
            for c, ch in enumerate(row):
                if ch == "S":
                    start = base + c
                elif ch == "E":
                    end = base + c
                grid.append(ch)
        answers.append(str(shortest_path(grid, rows, cols, start, end)))
    return answers


def main():
    """Find the unique .in file in /input, solve it, write /output/*.out."""
    names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    name = names[0]
    with open(os.path.join("/input", name), "r", encoding="utf-8") as fh:
        text = fh.read()
    answers = solve_text(text)
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
