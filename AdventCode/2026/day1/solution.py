from heapq import heapify, heappush, heappop, nlargest, nsmallest

def main():
    rawData = loadData('input.txt')

    
    answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)
    

    
    print(answerP1)


def solve2(data):
        
    idDict: dict = {}
    minHeap = []
    heapify(minHeap)
    total = 1

    for val in data:
        if val in idDict:
            idDict[val] += 1
        else:
            idDict[val] = 1

    for key, val in idDict.items():
        idTup = (val, int(key))
        heappush(minHeap, idTup)

    temp = nsmallest(3, minHeap)
    total = temp[0][1] * temp[1][1] * temp[2][1] 

    return total


def solve1(data):
    idDict: dict = {}
    maxHeap = []
    heapify(maxHeap)
    total = 1

    for val in data:
        if val in idDict:
            idDict[val] += 1
        else:
            idDict[val] = 1

    for key, val in idDict.items():
        idTup = (-val, int(key))
        heappush(maxHeap, idTup)

    # This code is theoretically faster time complexity wise. Being O(n log(k)).
    temp = nsmallest(3, maxHeap)
    total = temp[0][1] * temp[1][1] * temp[2][1] 

    # This code was sufficient for the problem, but was theoretically slower. Being (n + k log(n))
    #   beacuse hepify takes O(n) in-place, and each heappop takes O(log(n)).
    # for i in range(3):
    #     temp = heappop(maxHeap)
    #     total *= temp[1]

    

    return total


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()