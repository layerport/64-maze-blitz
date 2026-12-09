# 64-Maze Blitz — Fastest Python Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/layerport/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/layerport/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
bounty on make.fun. `main.py` (Python 3.13, standard library only, no
network) reads a batch of grid mazes and writes, one line per maze, the
minimum number of 4-directional steps from `S` to `E` — or `-1` when `E`
cannot be reached.

## How it works

Speed is the whole competition, so every hot loop is kept flat:

- The whole input is read once and split on whitespace in C.
- Each maze is copied into a single flat `bytearray` padded with a wall
  border, so neighbours never need a bounds check and rows can never
  run together (no wrapping, no row bleed).
- The search is a layer-by-layer breadth-first search over flat integer
  indices, with a `bytearray` for "seen" and plain lists as frontiers —
  no `(row, col)` tuples, no dicts, no sets, no per-cell objects.
- `E` is reported the moment it is discovered, so the final layer is
  never expanded.

## Running it

Grading mode (the default): the batch is the single `*.in` file inside
`/input`, and the answers go to `/output/<id>.out`:

```sh
python3 main.py
```

For local testing the directories can be overridden:

```sh
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

With no `.in` file under `/input`, the batch is read from stdin and the
answers are printed, so the listing's sample check passes too:

```sh
python3 main.py < sample.txt
```

## Sample

Input (`sample.txt`):

```text
2
4 5
S.#..
..#..
.#..E
.....
3 3
S#E
###
...
```

Output:

```text
8
-1
```

## Local verification

Timed on one CPU (`taskset -c 0`, Python 3.12.3 locally; the grader
pins Python 3.13.17), best of 3 runs including interpreter start-up:

| case | cells | result | wall time |
| --- | --- | --- | --- |
| ex1-brief | 29 | byte-identical to reference | 0.029 s |
| ex2-edges | 15 mazes | byte-identical to reference | 0.029 s |
| p1-practice | ~212,000 | byte-identical to reference | 0.066 s |

Every case sits well under half of the 0.75 s cap. The solver was also
checked against two independent implementations (a plain dist-list BFS
and a bidirectional BFS) on ~20,000 randomly generated mazes — open,
sparse, dense, near-critical and serpentine — with no disagreement, and
against stress inputs at the rules' maxima (a 120x120 open grid, a
64-maze batch near 250,000 cells, a 117x117 serpentine corridor, and an
unreachable maze with `E` boxed in a pocket).

## Layout

- `main.py` — the solver (the entrypoint).
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file naming the payout wallet.

## License

MIT — see `LICENSE`.
