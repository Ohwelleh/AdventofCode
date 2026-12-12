import numpy as np

def main():
    rawData = loadData('input.txt')
    rawData1 = [list(char) for char in rawData]
    rawData1 = np.array(rawData1)

    # answerP1 = solve1(rawData1.copy())
    answerP2 = solve2(rawData1.copy())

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

            # if not (0 <= newR < rows and 0 <= newC < cols) or grid[newR, newC] == "#":
            #     if dir in conns:
            #         ok = False
            #         break
            #     elif grid[newR, newC] in CONN:
            #         connectBack = OPPOSITE[dir] in CONN[grid[newR, newC]]
            #         if (dir in conns) != connectBack:
            #             ok = False
            #             break
        if ok:
            result.add(trace)

    return result        

def trace_chain(grid, start_r, start_c, from_r, from_c):
    """Follow resolved chain from (start_r, start_c) away from (from_r, from_c).
    Returns (r, c) of the other unresolved end, or (None, None)."""
    rows, cols = grid.shape
    r, c = start_r, start_c
    visited = {(from_r, from_c), (start_r, start_c)}

    while True:
        next_found = False
        for d in ALL_DIRS:
            dr, dc = DELTA[d]
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if (nr, nc) in visited:
                continue
            if grid[nr, nc] in CONN:
                if OPPOSITE[d] in CONN[grid[nr, nc]]:
                    visited.add((nr, nc))
                    r, c = nr, nc
                    next_found = True
                    break
            elif grid[nr, nc] == '.':
                return (nr, nc)
        if not next_found:
            return (None, None)

def loop_closers(grid):
    """For each unresolved cell, find directions that would close a premature loop.
    Rule: if a neighbor is a resolved tile connecting to us, trace its chain.
    If the other chain end is adjacent to us, that direction is forbidden."""
    rows, cols = grid.shape
    forbidden = {}

    for r in range(rows):
        for c in range(cols):
            if grid[r, c] != '.':
                continue

            bad_dirs = set()
            for d in ALL_DIRS:
                dr, dc = DELTA[d]
                nr, nc = r + dr, c + dc
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                if grid[nr, nc] in CONN:
                    if OPPOSITE[d] in CONN[grid[nr, nc]]:
                        end_r, end_c = trace_chain(grid, nr, nc, r, c)
                        if end_r is not None:
                            # Is the other end adjacent to (r,c)?
                            for d2 in ALL_DIRS:
                                dr2, dc2 = DELTA[d2]
                                if r + dr2 == end_r and c + dc2 == end_c:
                                    bad_dirs.add(d2)

            if bad_dirs:
                forbidden[(r, c)] = bad_dirs

    return forbidden

def propagateP2(grid):
    rows, cols = grid.shape
    changed = True
    while changed:
        changed = False
        forbidden = loop_closers(grid)

        for r in range(rows):
            for c in range(cols):
                if grid[r, c] == '.':
                    opts = possibleType(grid, r, c)
                    if not opts:
                        return None

                    # KEY: only filter when there's more than 1 option
                    if len(opts) > 1 and (r, c) in forbidden:
                        bad = forbidden[(r, c)]
                        opts = {t for t in opts if not bad & CONN[t]}
                        if not opts:
                            return None

                    if len(opts) == 1:
                        grid[r, c] = opts.pop()
                        changed = True
    return grid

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
    result = solver2Helper(data)
    TraceCost = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    }
    totalTime = 0
    # print(result)
    for r in range(result.shape[0]):
        for c in range(result.shape[1]):
            posFactor = 1 + r + (1000 * c)
            totalTime += posFactor * TraceCost.get(result[r, c], 0)

    return totalTime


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

def solver2Helper(grid: np.array):
    result = propagateP2(grid.copy())
    if result is None:
        print("propagateP2 failed, falling back to basic propagation")
        result = propagration(grid.copy())
    if result is None:
        print("BOTH propagation steps failed")
        return None
    grid = result

    for r in range(grid.shape[0]):
        for c in range(grid.shape[1]):
            if grid[r, c] == '.':
                opts = possibleType(grid, r, c)
                if not opts:
                    print(f"Contradiction at ({r},{c})")
                    return None
                for trace in sorted(opts):
                    grid[r, c] = trace
                    result = solver2Helper(grid)
                    if result is not None:
                        return result
                return None
    return grid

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



if __name__ == "__main__":
    main()