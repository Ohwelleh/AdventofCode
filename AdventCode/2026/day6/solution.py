import networkx as nx
import matplotlib.pyplot as plt

def main():
    rawData = loadData('input.txt')

    answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP1)


def solve2(data):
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


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()