import numpy as np
import sys

def main():
    rawData = loadData('input.txt')
    
    rawData2 = "\n".join(rawData)

    
    rawData1 = [list(char) for char in rawData]
    rawData1 = np.array(rawData1)

    # answerP1 = solve1(rawData1.copy())
    answerP2, solved = solve2(rawData2)

    print(answerP2)

TILES = ['|', '-', 'F', '7', 'L', 'J']
CONN = {
    '|': {'up', 'down'},
    '-': {'left', 'right'},
    'F': {'down', 'right'},
    '7': {'down', 'left'},
    'L': {'up', 'right'},
    'J': {'up', 'left'},
}
OPPOSITE = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
DELTA = {'up': (-1, 0), 'down': (1, 0), 'left': (0, -1), 'right': (0, 1)}
ALL_DIRS = ['up', 'down', 'left', 'right']

PRINTTIMES = {'|': 2, '-': 3, 'F' : 5, '7': 7, 'L': 11, 'J': 13}

UNKNOWN, ON, OFF = 0, 1, -1
U, D, L, R = 1, 2, 4, 8
SHAPES = {"|": U | D, "-": L | R, "F": D | R, "7": D | L, "L": U | R, "J": U | L}
TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def possibleType(grid: np.array, r: int, c: int):
    padded = np.pad(grid, 1 , constant_values='#')
    r, c = r + 1, c + 1
    result = set()

    for trace, conns in CONN.items():
        ok = True
        for dir in ALL_DIRS:
            newR, newC = DELTA[dir]

            n = padded[r + newR, c + newC]
            if n == '#':
                if dir in conns:
                    ok = False
                    break
            elif n in CONN:
                if (dir in conns) != (OPPOSITE[dir] in CONN[n]):
                    ok = False
                    break

        if ok:
            result.add(trace)

    return result        


def propagration(grid: np.array):

    rows,cols = grid.shape
    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r,c] == '.':
                    options = possibleType(grid, r, c)
                    if not options:
                        return None
                    if len(options) == 1:
                        grid[r, c] = options.pop()
                        changed = True
    return grid


def solve2(data):
    board = Board(data)
    solved = board.render(board.solve())
    return board.print_time(solved), solved


def solve1(data: np.array):
    result = propagration(data)
    TraceCost = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    }
    totalTime = 0
    for r in range(result.shape[0]):
        for c in range(result.shape[1]):
            posFactor = 1 + r + (1000 * c)
            totalTime += posFactor * TraceCost.get(result[r, c], 0)

    return totalTime


def solveHelper(grid: np.array):
    result = propagration(grid)
    if result is None:
        return None

    grid = result
    
    for r in range(grid.shape[0]):
        for c in range(grid.shape[1]):
            if grid[r, c] == '.':
                for trace in sorted(possibleType(grid, r, c)):
                    grid[r, c] = trace
                    result = solveHelper(grid)
                    if result is not None:
                        return result
                return None
    return grid

def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData


class Board:
    def __init__(self, text):
        self.grid = np.array([list(row) for row in text.split()])
        self.h, self.w = h, w = self.grid.shape
        self.open = self.grid != "#"
        n = h * w
        ids = np.arange(n).reshape(h, w)

        # One variable per edge between neighbouring cells. The last slot is a
        # dummy, permanently OFF, standing in for the board's border.
        across = np.stack([ids[:, :-1].ravel(), ids[:, 1:].ravel()], 1)
        down = np.stack([ids[:-1].ravel(), ids[1:].ravel()], 1)
        self.ends = np.concatenate([across, down])
        m = self.m = len(self.ends)
        self.cell_edges = np.full((n, 4), m)          # order: U, D, L, R
        na = len(across)
        e = np.arange(m)
        self.cell_edges[across[:, 0], 3] = e[:na]
        self.cell_edges[across[:, 1], 2] = e[:na]
        self.cell_edges[down[:, 0], 1] = e[na:]
        self.cell_edges[down[:, 1], 0] = e[na:]
        self.cells = np.flatnonzero(self.open.ravel())

        self.start = np.zeros(m + 1, np.int8)
        self.start[m] = OFF
        self.start[:m][~self.open.ravel()[self.ends].all(1)] = OFF
        for (r, c), ch in np.ndenumerate(self.grid):
            if ch in SHAPES:
                for bit, edge in zip((U, D, L, R), self.cell_edges[r * w + c]):
                    want = ON if SHAPES[ch] & bit else OFF
                    if self.start[edge] == -want:
                        raise ValueError(f"given trace at {(r, c)} is impossible")
                    self.start[edge] = want

    def degree_rules(self, s):
        """Every trace has exactly two connections. Vectorised, to a fixpoint."""
        ce = self.cell_edges[self.cells]
        while True:
            v = s[ce]
            on, unk = (v == ON).sum(1), (v == UNKNOWN).sum(1)
            if ((on > 2) | (on + unk < 2)).any():
                return False
            off = ce[(on == 2) & (unk > 0)]
            off = off[s[off] == UNKNOWN]
            add = ce[(on + unk == 2) & (unk > 0)]
            add = add[s[add] == UNKNOWN]
            if not off.size and not add.size:
                return True
            if np.intersect1d(off, add).size:
                return False
            s[off], s[add] = OFF, ON

    def loop_rules(self, s):
        """No small loops. Returns (ok, changed)."""
        parent = list(range(self.h * self.w))
        size = [1] * len(parent)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total, closed = len(self.cells), []
        for a, b in self.ends[s[:-1] == ON].tolist():
            a, b = find(a), find(b)
            if a == b:
                closed.append(a)
            else:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
        if closed:
            return size[find(closed[0])] == total, False
        changed = False
        unk = np.flatnonzero(s[:-1] == UNKNOWN)
        for edge, (a, b) in zip(unk.tolist(), self.ends[unk].tolist()):
            a = find(a)
            if a == find(b) and size[a] < total:
                s[edge] = OFF
                changed = True
        return True, changed

    def two_connected(self, s):
        """A single loop needs the possible graph to be connected, with no
        cell or edge whose removal splits it (iterative Tarjan)."""
        nbr = [[] for _ in range(self.h * self.w)]
        for a, b in self.ends[s[:-1] != OFF].tolist():
            nbr[a].append(b)
            nbr[b].append(a)
        root = int(self.cells[0])
        seen, low = {root: 0}, {root: 0}
        stack, root_kids = [(root, -1, iter(nbr[root]))], 0
        while stack:
            x, up, it = stack[-1]
            for y in it:
                if y not in seen:
                    seen[y] = low[y] = len(seen)
                    stack.append((y, x, iter(nbr[y])))
                    root_kids += x == root
                    break
                if y != up:
                    low[x] = min(low[x], seen[y])
            else:
                stack.pop()
                if up >= 0:
                    low[up] = min(low[up], low[x])
                    if low[x] > seen[up] or (up != root and low[x] >= seen[up]):
                        return False
        return len(seen) == len(self.cells) and root_kids <= 1

    def propagate(self, s):
        while True:
            if not self.degree_rules(s):
                return False
            ok, changed = self.loop_rules(s)
            if not ok:
                return False
            if not changed:
                return self.two_connected(s)

    def pick_edge(self, s):
        v = s[self.cell_edges[self.cells]]
        on, unk = (v == ON).sum(1), (v == UNKNOWN).sum(1)
        score = np.where(unk > 0, (on == 1) * 10 - unk, -99)
        i = int(score.argmax())
        if score[i] == -99:
            return None
        return self.cell_edges[self.cells[i]][v[i] == UNKNOWN][0]

    def solve(self):
        # Grid cells alternate colour along any loop, so the counts must match.
        rows, cols = np.nonzero(self.open)
        if 2 * ((rows + cols) % 2).sum() != len(rows):
            raise ValueError("no single loop can exist")
        todo = [self.start.copy()]
        while todo:
            s = todo.pop()
            if not self.propagate(s):
                continue
            edge = self.pick_edge(s)
            if edge is None:
                return s
            for value in (OFF, ON):          # ON is popped (tried) first
                t = s.copy()
                t[edge] = value
                todo.append(t)
        raise ValueError("no solution")

    def render(self, s):
        on = s[self.cell_edges] == ON
        code = (on * [U, D, L, R]).sum(1).reshape(self.h, self.w)
        lookup = np.full(16, "#")
        for ch, mask in SHAPES.items():
            lookup[mask] = ch
        return np.where(self.open, lookup[code], "#")

    def print_time(self, solved):
        rows, cols = np.indices(solved.shape)
        base = sum((solved == ch) * t for ch, t in TIMES.items())
        return int((base * (1 + rows + 1000 * cols)).sum())



if __name__ == "__main__":
    main()
    # with open(sys.argv[1] if len(sys.argv) > 1 else "input.txt") as f:
    #     answer, solved = solve2(f.read())
    # # print("\n".join("".join(row) for row in solved))
    # print(answer)
