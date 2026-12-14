from __future__ import annotations
import numpy as np
from heapq import heapify, heappop, heappush

class Node:

    # This code is from WolfpackWilson. I wanted to implement the A* algorithm
    #   using Numpy and found his repo. I used it to help understand the algorithm
    #   better.
    #
    #   Source: https://gist.github.com/WolfpackWilson/9e12a21859b50e309394fdfc5aba67d9

    def __init__(self, point: tuple, *, parent: Node = None):

        
        self.pos = point
        self.x, self.y = point

        self.g = 0 # Distance between current node and start node.
        self.h = 0 # Heuristic distance between current node and end node.
        self.f = 0 # Total cost of utilizing the node.

        self.parent = parent
    def __repr__(self):
        return '<Node %s, f=%s>' % (str(self.pos), str(round(self.f, 2)))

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

    def manhattan_dist(self, node: Node) -> int:
        """Return the Manhattan distance given another node."""
        return abs(self.x - node.x) + abs(self.y - node.y)

    def euclidean_dist(self, node: Node) -> float:
        """Return the Euclidean distance given another node."""
        return ((self.x - node.x) ** 2 + (self.y - node.y) ** 2) ** 0.5

    def to_coord(self, vector: tuple, parent: bool = True) -> Node:
        """Return a new Node object from a direction vector."""
        return Node((self.x + vector[0], self.y + vector[1]), parent=self if parent else None)

    def pos_in_bdry(self, boundary: tuple) -> bool:
        """Return whether the Node is in the boundary."""
        x, y = boundary
        return (0 <= self.x < x) and (0 <= self.y < y)

    @staticmethod
    def trace_path(node: Node):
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
            self.startPos.append(Node((int(rowCord), int(colCord))))

        self.endPos = []
        for rowCord, colCord in zip(*np.where(self.grid == 'S')):
            self.endPos.append(Node((int(rowCord), int(colCord))))


    def __str__(self):
        return f'Maze:\n {np.array2string(self.grid)}\n StartPos: {self.startPos} \n endPos: {self.endPos}\n'

    def sumCosts(n: list[Node]):
        return int(sum(i.g for i in n))

    def astarSolve(self, StartNode: Node, TargetNode: Node):
            
        # This code is from WolfpackWilson. I wanted to implement the A* algorithm
        #   using Numpy and found his repo. I used it to help understand the algorithm
        #   better.
        #
        #   Source: https://gist.github.com/WolfpackWilson/9e12a21859b50e309394fdfc5aba67d9
        #

        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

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

            # Travel to neighbour nodes.
            for dir in directions:
                childNode = currentNode.to_coord(dir)

                # Check if outside grid.
                if not childNode.pos_in_bdry(self.grid.shape):
                    continue

                # Check if traversed or if barrier exits.
                if closedNodes[childNode.pos] == '#':
                    continue

                # Update node parameters.
                childNode.g = childNode.parent.g + childNode.euclidean_dist(currentNode)
                childNode.h = childNode.manhattan_dist(TargetNode)
                childNode.f = childNode.g + childNode.h

                heappush(openNodes, childNode)

            # Close the current node.
            closedNodes[currentNode.pos] = '#'

        # Exit if no target found.
        raise Warning('No Path Found.')


    def productCosts2(n: list[list[Node]]):
        product = 1
        for r in n:
            product *= r[0].f
        return product

    def astarSolve2(self, StartNode: dict[int, Node], TargetNode: dict[int, Node]):

        # This code is from WolfpackWilson. I wanted to implement the A* algorithm
        #   using Numpy and found his repo. I used it to help understand the algorithm
        #   better. Used Claude to help modify for mutli-move of robots.
        #
        #   Source: https://gist.github.com/WolfpackWilson/9e12a21859b50e309394fdfc5aba67d9
        #

        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

        # Accept either a list (like self.startPos) or a dict
        starts = list(StartNode.values()) # if isinstance(StartNode, dict) else StartNode
        targets = list(TargetNode.values()) # if isinstance(TargetNode, dict) else TargetNode

        count = 0   # tie-breaker so heapq never has to compare lists of Nodes
        openNodes = [(0, 0, count, starts)]   # (f, g, count, one Node per start)
        closedNodes = set()                   # combinations of positions already expanded

        while openNodes:
            _, g, _, currentNodes = heappop(openNodes)
            state = tuple(n.pos for n in currentNodes)

            # Exit if every start is on its own target.
            if all(n.pos == t.pos for n, t in zip(currentNodes, targets)):
                return currentNodes

            if state in closedNodes:
                continue
            closedNodes.add(state)

            # Each direction is applied to all the nodes.
            for dir in directions:
                childNodes = []
                for currentNode, target in zip(currentNodes, targets):
                    childNode = currentNode.to_coord(dir)

                    # Outside grid or barrier: this one stays where it is.
                    if (not childNode.pos_in_bdry(self.grid.shape)
                            or self.grid[childNode.pos] == '#'):
                        childNode = Node(currentNode.pos, parent=currentNode)

                    childNode.g = currentNode.g + 1 # currentNode.g + currentNode.manhattan_dist(childNode)
                    childNode.h = childNode.manhattan_dist(target)
                    childNode.f = childNode.g + childNode.h
                    childNodes.append(childNode)

                if tuple(n.pos for n in childNodes) in closedNodes:
                    continue

                # The node furthest from its target sets the minimum moves left.
                h = max(n.manhattan_dist(t) for n, t in zip(childNodes, targets))
                count += 1
                heappush(openNodes, (g + 1 + h, g + 1, count, childNodes))

        # Exit if no target found.
        raise Warning('No Path Found.')