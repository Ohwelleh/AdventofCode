import re
import numpy as np
from fractions import Fraction

def main():
    rawData = loadData('input.txt')

    # answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP2)



def getInstructions(loc: str):
    loc = loc.strip()

    directLoc = re.match(r'(\w+) is at ([+-]?\d+),([+-]?\d+)$', loc)
    if directLoc:
        return directLoc.group(1), 'at', (int(directLoc.group(2)), int(directLoc.group(3)))

    fromLoc = re.match(r'(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$', loc)
    if fromLoc:
        return fromLoc.group(1), 'from', (int(fromLoc.group(2)), int(fromLoc.group(3)), fromLoc.group(4))

    betweenLoc = re.match(r'(\w+) is between (\w+) and (\w+)$', loc)
    if betweenLoc:
        return betweenLoc.group(1), 'between', (betweenLoc.group(2), betweenLoc.group(3))

    raise ValueError(f"Unparsed line: {loc}")


def solve2(data):

    names = set()
    for inst in data:
        
        name, kind, args = getInstructions(inst)
        names.add(name)

        if kind == 'from':
            names.add(args[2])
        elif kind == 'between':
            names.add(args[0])
            names.add(args[1])

    idx = {name: i for i, name in enumerate(sorted(names))}
    nVar = len(idx)
    nEq = len(data)

    # building dense matrixes for x and y
    Ax = np.zeros((nEq, nVar), dtype=np.float64)
    Ay = np.zeros((nEq, nVar), dtype=np.float64)
    bx = np.zeros(nEq, dtype=np.float64)
    by = np.zeros(nEq, dtype=np.float64)


    for i, line in enumerate(data):
        name, kind, args = getInstructions(line)
        if kind == 'at':
            Ax[i, idx[name]] = 1.0
            Ay[i, idx[name]] = 1.0
            bx[i] = args[0]
            by[i] = args[1]
        elif kind == 'from':
            Ax[i, idx[name]] = 1.0
            Ax[i, idx[args[2]]] = -1.0
            Ay[i, idx[name]] = 1.0
            Ay[i, idx[args[2]]] = -1.0
            bx[i] = args[0]
            by[i] = args[1]
        else:  # between
            Ax[i, idx[name]] = 2.0
            Ax[i, idx[args[0]]] = -1.0
            Ax[i, idx[args[1]]] = -1.0
            Ay[i, idx[name]] = 2.0
            Ay[i, idx[args[0]]] = -1.0
            Ay[i, idx[args[1]]] = -1.0

    # Solve
    # x_sol= np.linalg.solve(Ax, bx)
    # y_sol = np.linalg.solve(Ay, by)

    x_sol, *_ = np.linalg.lstsq(Ax, bx, rcond=None)
    y_sol, *_ = np.linalg.lstsq(Ay, by, rcond=None)

    # Convert to exact halves
    x_val = Fraction(x_sol[idx['X']]).limit_denominator(2)
    y_val = Fraction(y_sol[idx['X']]).limit_denominator(2)

    return f"{x_val},{y_val}"



def solve1(data):
    removeWords = {'is', 'at', 'from', 'between', 'and'}
    knownLocation = {}
    betweenLocation = {}
    fromLocation = {}
    shovelBetween = []
    shovelFrom = []

    for inst in data:
        if "X" in inst:
            print(inst)
            if "between" in inst:
                result = " ".join(word for word in inst.split() if word not in removeWords)
                shovelBetween = result.split()
            else:
                result = " ".join(word for word in inst.split() if word not in removeWords)
                shovelFrom = result.split()
            continue

        if "at" in inst:
            
            result = " ".join(word for word in inst.split() if word not in removeWords)
            result = result.split()
            label = result[0]
            locVal = result[1].split(",")
            location = (int(locVal[0]), int(locVal[1]))
            
            knownLocation[label] = location
            continue

        elif "between" in inst:
            result = " ".join(word for word in inst.split() if word not in removeWords)
            result = result.split()
            label = result[0]
            location = (result[1], result[2])

            betweenLocation[label] = location
        else:
            result = " ".join(word for word in inst.split() if word not in removeWords)
            result = result.split()
            label = result[0]
            locVal = result[1].split(",")
            fromLabel = result[2]
            location = (fromLabel, int(locVal[0]), int(locVal[1]))

            fromLocation[label] = location

    shovelNotFound = True
    
    while shovelNotFound:
    
        shovelNotFound, coordinates = checkShovel(shovelBetween, shovelFrom, knownLocation)

        if not shovelNotFound: 
            return coordinates
        
        deleteKeys = []
        for k, v in fromLocation.items():
            if v[0] not in knownLocation: continue

            xCoord = knownLocation[v[0]][0]
            yCoord = knownLocation[v[0]][1]

            knownLocation[k] = (xCoord + v[1], yCoord + v[2])

            deleteKeys.append(k)

        for k in deleteKeys:
            del fromLocation[k]

        deleteKeys = []

        for k, v in betweenLocation.items():
            if v[0] not in knownLocation or v[1] not in knownLocation: 
                continue

            xCoord1 = knownLocation[v[0]][0]
            yCoord1 = knownLocation[v[0]][1]

            xCoord2 = knownLocation[v[1]][0]
            yCoord2 = knownLocation[v[1]][1]

            newX = (xCoord1 + xCoord2) / 2
            newY = (yCoord1 + yCoord2) / 2

            knownLocation[k] = (newX, newY)

            deleteKeys.append(k)

        for k in deleteKeys:
            del betweenLocation[k]

    return 1


def checkShovel(b, f, loc):
    if b:
        label1 = b[1]
        label2 = b[2]

        if label1 in loc and label2 in loc:
            xCord = (loc[label1][0] + loc[label2][0]) / 2
            yCord = (loc[label1][1] + loc[label2][1]) / 2

            return False, (xCord, yCord)

    else:
        label1 = f[2]

        if label1 in loc:
            labelX = loc[label1][0]
            labelY = loc[label1][1]

            tempVal = f[1].split(",")

            return False, (labelX + int(tempVal[0]), labelY + int(tempVal[1]))

    return True, (None, None)



        

def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()