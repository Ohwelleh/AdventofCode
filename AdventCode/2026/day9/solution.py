def main():
    rawData = loadData('sample.txt')

    answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP1)

# TRACE POSITIONS = (X, Y)
FTRACE = (1, 1)
SEVENTRACE = (-1, 1)
LTRACE = (1, -1)
JTRACE = (-1, -1)
TRACEPOS = {'F' : FTRACE, '7': SEVENTRACE, 'L': LTRACE, 'J': JTRACE}

PRINTTIMES = {'|': 2, '-': 3, 'F' : 5, '7': 7, 'L': 11, 'J': 13}


def solve2(data):
    return 2


def solve1(data):
    return 1


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()