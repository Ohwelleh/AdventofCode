from itertools import combinations

def main():
    rawData = loadData('input.txt')

    # answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP2)


def solve2(data):

    rawPoints = {(rowInd,colInd) for rowInd, row in enumerate(data)
                 for colInd, c in enumerate(row) if c =="#"}

    allPoints = list(rawPoints)
    found = set()

    for i in range(len(allPoints)):
        for j in range(i+1, len(allPoints)):
            pt1, pt2 = allPoints[i], allPoints[j]
            dx, dy = pt2[0] - pt1[0], pt2[1] - pt1[1]

            # Checking the points located a -90degree and 90degrees
            for rdx, rdy in [(dy, -dx), (-dy, dx)]:
                rp3 = (pt2[0] + rdx, pt2[1] + rdy)
                rp4 = (pt1[0] + rdx, pt1[1] + rdy)

                if rp3 in allPoints and rp4 in allPoints:
                    found.add(frozenset((pt1, pt2, rp3, rp4)))
                    
      
    
    x = [set(s) for s in found]
    return len(x)


def solve1(data):
    lastRow = len(data) - 1
    totalSquares = 0

    for currentRow, row in enumerate(data):
        
        indices = [i for i, c in enumerate(row) if c == '#']
        uniqueCombos = list(combinations(indices, 2))

        for comb in uniqueCombos:
            distance = comb[1] - comb[0]
            checkRow = currentRow + distance
            if checkRow > lastRow: 
                continue

            if(data[checkRow][comb[0]] == '#') and (data[checkRow][comb[1]] == '#'):
                totalSquares += 1
        
        

    return totalSquares


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()