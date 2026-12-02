import networkx as nx
from collections import OrderedDict

def main():
    rawData = loadData('input.txt')

    weightedGraph = createGraph()

    answerP1 = solve1(rawData, weightedGraph)

    rawData = p2Helper(rawData)
    answerP2 = solve2(rawData, weightedGraph)

    print(answerP2)


def solve2(data, g):
    startingNodes = ['r', 'o', 'y', 'g', 'b', 'v']
    startingIndex = 0
    totalCost = 0


    for n in data:
        if n == startingNodes[startingIndex]:
            if n == 'v':
                startingIndex = 0
            else:
                startingIndex += 1
            totalCost += nx.dijkstra_path_length(g, startingNodes[startingIndex], n, weight='weight')
            totalCost += 1
        else:
            totalCost += nx.dijkstra_path_length(g, startingNodes[startingIndex], n, weight='weight')
        startingIndex = startingNodes.index(n)

    
    return totalCost



def solve1(data, g):
    rawChar = list(data[0])
    startingNodes = ['r', 'o', 'y', 'g', 'b', 'v']
    startingIndex = 0
    totalCost = 0


    for n in rawChar:
        if n == startingNodes[startingIndex]:
            if n == 'v':
                startingIndex = 0
            else:
                startingIndex += 1
            totalCost += nx.dijkstra_path_length(g, startingNodes[startingIndex], n, weight='weight')
            totalCost += 1
        else:
            totalCost += nx.dijkstra_path_length(g, startingNodes[startingIndex], n, weight='weight')
        startingIndex = startingNodes.index(n)

    
    return totalCost

def p2Helper(data):
    frequency = OrderedDict([('r', 0), ('v', 0), ('b', 0), ('g', 0), ('y', 0), ('o', 0)])
    tempChar = []
    rawChar = list(data[0])
    for n in rawChar:
        if n in frequency:
            frequency[n] += 1
        else:
            frequency[n] = 1

    for key, val in frequency.items():
        while val > 0:
            tempChar.append(key)
            val -= 1

    return tempChar

def createGraph() -> nx.DiGraph:
    graph = nx.DiGraph()
    graph.add_edge('r', 'o', weight=1)
    graph.add_edge('o', 'y', weight=1)
    graph.add_edge('y', 'g', weight=1)
    graph.add_edge('g', 'b', weight=1)
    graph.add_edge('b', 'v', weight=1)
    graph.add_edge('v', 'r', weight=1)

    return graph



def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()