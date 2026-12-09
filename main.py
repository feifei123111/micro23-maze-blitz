#!/usr/bin/env python3
"""64-Maze Blitz: fastest Python solver.

Reads a batch of mazes from stdin, writes one line per maze to stdout:
the minimum number of 4-directional steps from 'S' to 'E', or -1 if
unreachable. Input: line 1 is T (1..64); each maze begins with 'R C'
(2 <= R, C <= 120), followed by R lines of C characters ('.', '#', 'S',
'E'). Pure stdlib; the whole batch is parsed as bytes in one split.

Speed trick: each maze is padded with a one-cell wall border, so the BFS
inner loop needs no edge checks at all — only a wall test and a visited
test. The queue is a plain list with a head pointer.
"""

import sys

WALL = 35  # ord('#')


def shortest(grid, rows, cols, start, goal):
    """Level-by-level BFS on a padded grid; grid is a bytearray.

    Visited cells are marked by writing the wall byte over them, so the
    inner loop needs exactly one cell test per neighbour: a cell is either
    a wall, already visited, or new. The wall border makes every neighbour
    in-bounds, so there are no edge checks at all.
    """
    width = cols + 2
    wall = WALL
    grid[start] = wall
    frontier = [start]
    depth = 0
    while frontier:
        depth += 1
        nxt = []
        append = nxt.append
        for cur in frontier:
            up = cur - width
            if grid[up] != wall:
                if up == goal:
                    return depth
                grid[up] = wall
                append(up)
            down = cur + width
            if grid[down] != wall:
                if down == goal:
                    return depth
                grid[down] = wall
                append(down)
            left = cur - 1
            if grid[left] != wall:
                if left == goal:
                    return depth
                grid[left] = wall
                append(left)
            right = cur + 1
            if grid[right] != wall:
                if right == goal:
                    return depth
                grid[right] = wall
                append(right)
        frontier = nxt
    return -1


def solve():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    t = int(tokens[0])
    pos = 1
    out = []
    for _ in range(t):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        pad = b"#" * width
        grid = bytearray(pad)
        start = -1
        goal = -1
        for r in range(rows):
            line = tokens[pos]
            pos += 1
            grid += b"#"
            grid += line
            grid += b"#"
            s = line.find(b"S")
            if s >= 0:
                start = (r + 1) * width + s + 1
            e = line.find(b"E")
            if e >= 0:
                goal = (r + 1) * width + e + 1
        grid += pad
        out.append(str(shortest(grid, rows, cols, start, goal)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
