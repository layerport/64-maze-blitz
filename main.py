#!/usr/bin/env python3
"""64-Maze Blitz -- fastest exact shortest-path solver for grid mazes.

Reads a batch of mazes and writes, one line per maze, the fewest
4-directional steps from 'S' to 'E' (or -1 when 'E' cannot be reached).

Grading mode (the default): the batch is the single *.in file inside
/input and the answers go to /output/<id>.out.  The directories can be
overridden with MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR for local runs.
When /input holds no .in file, the batch is read from stdin and the
answers are printed, so the listing's sample check also passes.

Speed notes (this is a fastest-CPU competition, so every hot loop is
kept flat):
  * the whole input is read once and split on whitespace in C;
  * each maze is copied into one flat bytearray padded with a wall
    border, so neighbours never need a bounds check and rows can never
    run together;
  * the search is a layer-by-layer breadth-first search over flat int
    indices, with a bytearray for "seen" and plain lists as frontiers
    -- no (row, col) tuples, no dicts, no sets, no per-cell objects
    at all.  'E' is reported the moment it is discovered, so the
    final layer is never expanded.
"""

import os
import sys

WALL = 35  # ord('#')
OPEN_S = 83  # ord('S')
OPEN_E = 69  # ord('E')


def shortest(grid, width, start, end):
    """Fewest 4-directional steps from start to end, or -1.

    grid is a flat bytearray padded with '#' on every side, width is
    its row length (columns + 2), start/end are flat indices.  The
    padding makes every neighbour index valid, so no bounds check is
    needed inside the loop.
    """
    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]
    steps = 0
    while frontier:
        steps += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            # Up.
            v = u - width
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    return steps
                seen[v] = 1
                append(v)
            # Down.
            v = u + width
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    return steps
                seen[v] = 1
                append(v)
            # Left.
            v = u - 1
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    return steps
                seen[v] = 1
                append(v)
            # Right.
            v = u + 1
            if not seen[v] and grid[v] != WALL:
                if v == end:
                    return steps
                seen[v] = 1
                append(v)
        frontier = nxt
    return -1


def solve_all(data):
    """Solve every maze in one input batch; return the answers as bytes."""
    toks = data.split()
    if not toks:
        return b""
    total = int(toks[0])
    pos = 1
    count = len(toks)
    out = []
    for _ in range(total):
        if pos + 1 >= count:
            break
        rows = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        width = cols + 2
        grid = bytearray(b"#") * (width * (rows + 2))
        start = -1
        end = -1
        # Rows land one cell in from the padding on each side.
        base = width + 1
        for r in range(rows):
            row = toks[pos]
            pos += 1
            at = base + r * width
            grid[at:at + cols] = row
            s = row.find(b"S")
            if s >= 0:
                start = at + s
            e = row.find(b"E")
            if e >= 0:
                end = at + e
        out.append(str(shortest(grid, width, start, end)))
    return ("\n".join(out) + "\n").encode("ascii")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_file = None
    try:
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                in_file = os.path.join(in_dir, name)
                break
    except OSError:
        in_file = None
    if in_file is not None:
        with open(in_file, "rb") as fh:
            data = fh.read()
        answers = solve_all(data)
        stem = os.path.basename(in_file)[:-3]
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
            fh.write(answers)
    else:
        # No batch file: fall back to stdin/stdout (sample check).
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve_all(data))


if __name__ == "__main__":
    main()
