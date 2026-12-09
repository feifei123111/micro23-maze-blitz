# 64-Maze Blitz: Fastest Python Solver Wins — build notes

Competition: u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
($2 pool; closes 2026-12-15 09:00 Beijing)
Rule: main.py in Python reads a batch of 2D grid mazes and writes one line
per maze: the minimum number of 4-directional steps from 'S' to 'E', or -1
if unreachable. Line 1 is integer T (1..64). Each maze begins with 'R C'
(2 <= R, C <= 120), then R lines of C characters ('.', '#', 'S', 'E').
Pass every hidden test under 0.75 seconds; fastest total CPU time wins.

## Design (written fresh for this entry)

- Parse stdin as bytes and split on whitespace: no per-line I/O cost, and
  blank lines in the input are harmless.
- Pad each maze with a one-cell wall border. The padded grid makes all
  four neighbours always in-bounds, so the BFS inner loop needs no edge
  checks at all — only a wall test and a visited test.
- BFS over flat indices with a plain list as the queue and a head pointer
  (no deque overhead, no tuples). Distance array is a plain list of ints.
- Early exit the moment 'E' is first reached: BFS guarantees that is the
  shortest path.
- 'S' and 'E' found with bytes.find (C-level scan), then mapped into the
  padded grid with one divmod each.

## Verification

- Public sample (expected 8 / -1): run `python3 main.py < sample.txt |
  python3 check_sample.py` — prints "Sample passed."
- Cross-check: 300 random small mazes vs a reference deque BFS — all match.
- Worst-case stress (measured 2026-12-09, this machine): 64 mazes of
  120x120 all open, S and E in opposite corners: 0.29 s. Same batch with
  E fully walled off (full scan, -1): 0.28 s. Random 50%-wall batch:
  0.03 s. All well under the 0.75 s limit.
