# Shortest Path Blitz — Fastest Solver

Exact single-source shortest path solver for the make.fun competition
`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`.

## How it works

`main.py` (Python 3.13, standard library only) reads one case from
`/input/<id>.in` and writes one answer per query to `/output/<id>.out`.

- One Dijkstra run (binary heap, exact integers — no floats, so answers
  past 2^53 stay exact) per distinct query source, stopping as soon as
  every target asked from that source is settled.
- Queries are grouped by `(source, target)`, so repeated pairs are
  answered once.
- Distance arrays are versioned with a per-source token instead of being
  reallocated for every source, which keeps many-source cases cheap.
- Zero-weight edges, self-loops, parallel edges and `s == t` (answer 0)
  are all handled; unreachable targets answer `-1`.
- No standard input/output is used; input is parsed with a single
  `map(int, data.split())` pass.

## Layout

- `main.py` — the entrypoint.
- `LICENSE` — MIT.
