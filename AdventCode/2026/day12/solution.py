import re
from collections.abc import Callable, Hashable, Iterable, Iterator
from heapq import heappush, heappop
from typing import Any, TypeVar

# Typing
Grid = list[str]
Doors = dict[int, dict[int, int]]  # from side -> {to side: distance}
Cell = tuple[int, int]  # row, col
Port = tuple[int, int, int]  # row, col, side
Node = TypeVar("Node", bound=Hashable)


N, E, S, W = range(4)
STEP = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def parseData(data: str) -> tuple[dict[str, Grid], dict[str, Grid]]:
    parts = re.split(r'Room "(.)":', data)[1:]
    templates: dict[str, Grid] = {}
    mazes: dict[str, Grid] = {}

    for name, body in zip(parts[::2], parts[1::2]):
        t, m = body.strip().split("\n\n")
        templates[name], mazes[name] = t.split(), m.split()

    return templates, mazes

def dijkstra(graph: Callable[[Node], Iterable[tuple[Node, int]]], start: Node) -> dict[Node, int]:

    dist: dict[Node, int] = {}
    pq: list[tuple[int, Any]] = [(0, start)]
    while pq:
        d, u = heappop(pq)
        if u in dist:
            continue
        dist[u] = d
        for v, w in graph(u):
            if v not in dist:
                heappush(pq, (d + w, v))

    return dist

def maze_doors(g: Grid) -> Doors:
    n, m = len(g), len(g) // 2
    doors = [(0, m), (m, n - 1), (n - 1, m), (m, 0)]
    border = {(r, c) for r in range(n) for c in range(n)
              if (r in (0, n-1) or c in (0, n-1)) and g[r][c] == "."}
    assert border == set(doors), "expected one centred door per side"

    def nbrs(p: Cell) -> Iterator[tuple[Cell, int]]:
        for dr, dc in STEP:
            r, c = p[0] + dr, p[1] + dc
            if 0 <= r < n and 0 <= c < n and g[r][c] == ".":
                yield (r, c), 1

    out: Doors = {}
    for a, p in enumerate(doors):
        d = dijkstra(nbrs, p)
        out[a] = {b: d[q] for b, q in enumerate(doors) if b != a and q in d}
    return out


def combine(template: Grid, child: dict[str, Doors]) -> Doors:
    n, m = len(template), len(template) // 2

    def outside(r: int, c: int) -> bool:
        return not (0 <= r < n and 0 <= c < n)

    def nbrs(node: Port) -> Iterator[tuple[Port, int]]:
        r, c, side = node
        for other, w in child[template[r][c]][side].items():
            yield (r, c, other), w
        dr, dc = STEP[side]
        if not outside(r + dr, c + dc):
            yield (r + dr, c + dc, side ^ 2), 1

    mids: list[Port] = [(0, m, N), (m, n-1, E), (n-1, m, S), (m, 0, W)]
    edge: set[Port] = {p for i in range(n)
            for p in [(0, i, N), (i, n-1, E), (n-1, i, S), (i, 0, W)]}
    out: Doors = {}
    for p in edge:
        d = dijkstra(nbrs, p)
        if p in mids:
            a = mids.index(p)
            out[a] = {b: d[q] for b, q in enumerate(mids) if b != a and q in d}
        else:  # proves the shortcut: no path can use an off-centre door
            assert not any(q in d for q in edge - {p}), "off-centre door is usable"
    return out



def solve(data: str, recurse: int = 8) -> int:
    templates, mazes = parseData(data)
    blocks = {k: maze_doors(g) for k, g in mazes.items()}

    for _ in range(recurse + 1):
        blocks = {k: combine(t, blocks) for k, t in templates.items()}

    return blocks['T'][W][E]



if __name__ == "__main__":
    with open('input.txt', 'r') as f:
        print(solve(f.read()))