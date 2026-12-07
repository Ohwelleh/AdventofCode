import networkx as nx
from collections import deque


def main():
    rawData = loadData('input.txt')

    # answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP2)


def solve2(data):
    graph = nx.Graph()

    for item in data:
        gData = item.split("-")
        node = int(gData[0])
        edges = gData[1].split(",")
        for e in edges:
            graph.add_edge(node, int(e))

    given = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    gridPos = assignGridPos(graph)
    orientations = allorient()


    for orient in orientations:

        # Using light 1 to compute the translation.
        r1, c1 = gridPos[1]
        a1 = orient(r1, c1)

        dx = given[1][0] - a1[0]
        dy = given[1][1] - a1[1]

        # Verify with lights 2 and 3.
        if all(
            orient(*gridPos[n])[0] + dx == given[n][0] and
            orient(*gridPos[n])[1] + dy == given[n][1] for n in (2,3)
        ):
            
            r, c = gridPos[2026]
            a = orient(r, c)
            return (a[0] + dx, a[1] + dy)


    return 2



def solve1(data):

    graph = nx.Graph()

    for item in data:
        gData = item.split("-")
        node = int(gData[0])
        edges = gData[1].split(",")
        for e in edges:
            graph.add_edge(node, int(e))


    centerNodes = nx.center(graph)
    return centerNodes[0]



def assignGridPos(G: nx.Graph):

    # Find corners (degree 2)
    corners = [n for n, d in G.degree() if d == 2]

    # Walk perimeter from each corner to find its adjacent corner
    def walk_to_next_corner(start):
        prev, cur = None, start
        # First step from the corner
        for nb in G.neighbors(cur):
            prev, cur = cur, nb
            break

        while cur not in corners or cur == start:
            candidates = [nxt for nxt in G.neighbors(cur) if nxt != prev]
            if len(candidates) == 1:
                # Degree-2 node (corner): only one way forward
                prev, cur = cur, candidates[0]
            else:
                # Degree-3 node (edge): pick the perimeter direction
                # (always the one with lower degree)
                prev, cur = cur, min(candidates, key=lambda n: G.degree(n))
        return cur

    A = corners[0]
    B = walk_to_next_corner(A)

    # BFS distances from A and B
    def bfs(src):
        dist = {src: 0}
        q = deque([src])
        while q:
            node = q.popleft()
            for nb in G.neighbors(node):
                if nb not in dist:
                    dist[nb] = dist[node] + 1
                    q.append(nb)
        return dist

    dA = bfs(A)
    dB = bfs(B)
    side = dA[B] + 1  # grid is side × side

    # Invert Manhattan distances → (row, col)
    gridPos = {}
    for node in G.nodes():
        r = (dA[node] + dB[node] - (side - 1)) // 2
        c = (dA[node] - dB[node] + (side - 1)) // 2
        gridPos[node] = (r, c)

    return gridPos

def allorient():
 
    return [
        lambda r, c: (r, c),        # 0: identity
        lambda r, c: (r, -c),       # 1: reflect col
        lambda r, c: (-r, c),       # 2: reflect row
        lambda r, c: (-r, -c),      # 3: rotate 180
        lambda r, c: (c, r),        # 4: transpose (swap axes)
        lambda r, c: (c, -r),       # 5: swap + reflect row
        lambda r, c: (-c, r),       # 6: swap + reflect col
        lambda r, c: (-c, -r),      # 7: swap + rotate 180
    ]


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()