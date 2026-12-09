#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads a batch of mazes from /input/<id>.in and writes one answer line per
maze to /output/<id>.out: the minimum number of 4-directional steps from
'S' to 'E', or -1 when 'E' cannot be reached. Pure Python 3.13 standard
library, deterministic, no network.

When no /input directory with a .in file is present (the listing's local
sample check), it reads standard input and writes standard output instead.
"""

import os
import sys

WALL = 35  # ord('#')


def _solve_maze(grid, w, s, e):
    """Bidirectional BFS with an exact early stop.

    Both searches expand in FIFO order, always expanding the side whose
    next node is closer first.  Whenever the searches meet, the meeting
    edge gives a candidate answer; the search stops as soon as the lower
    bound on any still-undiscovered path (next S distance + next E
    distance + 1) reaches the best candidate found, which proves the
    best candidate is the true shortest path.  If either frontier is
    exhausted first, 'E' is unreachable.
    """
    n = len(grid)
    side = bytearray(n)  # 0 unseen, 1 reached from S, 2 reached from E
    dist = [0] * n
    side[s] = 1
    side[e] = 2
    qs = [s]
    qe = [e]
    hs = 0
    he = 0
    best = -1
    g = grid
    sd = side
    ds = dist
    while hs < len(qs) and he < len(qe):
        if ds[qs[hs]] <= ds[qe[he]]:
            u = qs[hs]
            hs += 1
            du = ds[u] + 1
            v = u - w
            sv = sd[v]
            if sv == 2:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 1
                ds[v] = du
                qs.append(v)
            v = u + w
            sv = sd[v]
            if sv == 2:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 1
                ds[v] = du
                qs.append(v)
            v = u - 1
            sv = sd[v]
            if sv == 2:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 1
                ds[v] = du
                qs.append(v)
            v = u + 1
            sv = sd[v]
            if sv == 2:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 1
                ds[v] = du
                qs.append(v)
        else:
            u = qe[he]
            he += 1
            du = ds[u] + 1
            v = u - w
            sv = sd[v]
            if sv == 1:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 2
                ds[v] = du
                qe.append(v)
            v = u + w
            sv = sd[v]
            if sv == 1:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 2
                ds[v] = du
                qe.append(v)
            v = u - 1
            sv = sd[v]
            if sv == 1:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 2
                ds[v] = du
                qe.append(v)
            v = u + 1
            sv = sd[v]
            if sv == 1:
                d = du + ds[v]
                if best < 0 or d < best:
                    best = d
            elif sv == 0 and g[v] != WALL:
                sd[v] = 2
                ds[v] = du
                qe.append(v)
        if best >= 0:
            if hs < len(qs) and he < len(qe):
                if ds[qs[hs]] + ds[qe[he]] + 1 >= best:
                    return best
            else:
                return best
    return best


def _parse_and_solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    append = out.append
    for _ in range(t):
        parts = lines[idx].split(b" ")
        idx += 1
        r = int(parts[0])
        c = int(parts[1])
        w = c + 2
        grid = bytearray(b"#" * w)
        for _ in range(r):
            grid += b"#"
            grid += lines[idx]
            idx += 1
            grid += b"#"
        grid += b"#" * w
        s = grid.find(b"S")
        e = grid.find(b"E")
        append(str(_solve_maze(grid, w, s, e)))
    return ("\n".join(out) + "\n").encode()


def main(argv):
    in_path = None
    out_path = None
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        try:
            names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
        except OSError:
            names = []
        if names:
            name = names[0]
            in_path = os.path.join(in_dir, name)
            out_path = os.path.join(out_dir, name[:-3] + ".out")
    if in_path is None:
        # No input file: fall back to standard input / output so the
        # listing's sample check works too.
        sys.stdout.buffer.write(_parse_and_solve(sys.stdin.buffer.read()))
        return 0
    with open(in_path, "rb") as f:
        data = f.read()
    result = _parse_and_solve(data)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
