from Maze import Maze, Node
from math import prod

def main():
    rawData = loadData('input.txt')
    boards = []
    for rawMaze in rawData:
        boards.append(Maze(rawMaze))

    answerP1 = solve1(boards)
    answerP2 = solve2(boards)

    print(answerP2)


def solve2(mazeList: list[Maze]):
    results: list[list[Node]] = []
    for m in mazeList:
        startPos = dict(enumerate(m.startPos))
        endPos = dict(enumerate(m.endPos))
  
        results.append(m.astarSolve2(startPos, endPos))

    
    return Maze.productCosts2(results)


def solve1(mazeList: list[Maze]):
    results: list[Node] = []
    for m in mazeList:
        startPos = m.startPos
        endPos = m.endPos
        finished = []

        for i, s in enumerate(startPos):
            
            finished.append(m.astarSolve(s, endPos[i]))

        results.append(finished)

    costList = [Maze.sumCosts(r) for r in results]

    return prod(costList)


def loadData(data: str):
    with open(data, 'r') as f:
        # lines = f.readlines()
        rawData = f.read().strip().split("\n\n")

    # linesData = lines[:-1] if lines[-1] == "" else lines
    # rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()

