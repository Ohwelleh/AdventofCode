import numpy as np
from heapq import heapify, heappop
from __future__ import annotations

class _Node:

    def __init__(self, point: tuple, *, parent: _Node = None):
        self.point = point
        self.x, self.y = point

        self.g = 0 # Distance between current node and start node.
        self.h = 0 # Heuristic distance between current node and end node.
        self.f = 0 # Total cost of utilizing the node.

        self.parent = parent
    def __repr__(self):
        return '<_Node %s, f=%s>' % (str(self.pos), str(round(self.f, 2)))

    def __lt__(self, other):
        return self.f < other.f

    def __gt__(self, other):
        return self.f > other.f

    def __le__(self, other):
        return self.f <= other.f

    def __ge__(self, other):
        return self.f >= other.f

    def __eq__(self, other):
        return self.f == other.f

    def __ne__(self, other):
        return self.f != other.f

    def manhattan_dist(self, node: _Node) -> int:
        """Return the Manhattan distance given another node."""
        return abs(self.x - node.x) + abs(self.y - node.y)

    def euclidean_dist(self, node: _Node) -> float:
        """Return the Euclidean distance given another node."""
        return ((self.x - node.x) ** 2 + (self.y - node.y) ** 2) ** 0.5

    def to_coord(self, vector: tuple, parent: bool = True) -> _Node:
        """Return a new _Node object from a direction vector."""
        return _Node((self.x + vector[0], self.y + vector[1]), parent=self if parent else None)

    def pos_in_bdry(self, boundary: tuple) -> bool:
        """Return whether the _Node is in the boundary."""
        x, y = boundary
        return (0 <= self.x < x) and (0 <= self.y < y)

    @staticmethod
    def trace_path(node: _Node):
        """Find the path from a node to the start."""
        path = [node.pos]

        while node.parent:
            path.append(node.parent.pos)
            node = node.parent

        path.reverse()
        return path

class Maze:
    def __init__(self, text):

        # Making 2d Numpy array of maze.
        self.grid = np.array([list(row) for row in text.split()])

        # Getting all the start positions,
        self.startPos = []
        for rowCord, colCord in zip(*np.where(self.grid == '@')):
            self.startPos.append((int(rowCord), int(colCord)))

        self.endPos = []
        for rowCord, colCord in zip(*np.where(self.grid == 'S')):
            self.endPos.append((int(rowCord), int(colCord)))

    def __str__(self):
        return f'Maze:\n {np.array2string(self.grid)}\n StartPos: {self.startPos} \n endPos: {self.endPos}\n'

    def astarSolve(self, StartNode: _Node, TargetNode: _Node):
        vectors = [(0, -1), (0, 1), (-1, 0), (1, 0)]

        StartNode.g = 0
        StartNode.h = StartNode.f = StartNode.manhattan_dist(TargetNode)

        openNodes = [StartNode]
        heapify(openNodes)
        closedNodes = self.grid.copy()

        while openNodes:
            currentNode = heappop(openNodes)

            # Exit if the target has been reached.
            if currentNode.pos == TargetNode.pos:
                return currentNode