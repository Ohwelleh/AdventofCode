import math
def main():
    rawData = loadData('input.txt')

    # answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP2)


def charAt(seed, pos):
    seedL = len(seed)
    while pos > seedL:
        d = pos - seedL

        N = math.isqrt(1 + 8 * d)
        while N * (N + 1) // 2 < d:
            N += 1
        while (N - 1) * N // 2 >= d:
            N -= 1

        pos = seedL + N * (N + 3) // 2 - pos

    return seed[pos - 1]

def solve2(data):
    seed = data[0].split(" ")[1]
    start = int(data[1].split(" ")[2])
    start = start + 100000000000000
    passLen = int(data[2].split(" ")[2])
   
    return ''.join(charAt(seed, start + i) for i in range(passLen))

def solve1(data):
    seed = data[0].split(" ")[1]
    start = int(data[1].split(" ")[2])
    passLen = int(data[2].split(" ")[2])
    end = start + passLen
    windowStart = 0
    windowEnd = 1
    
    while len(seed) < end:
        charWindow = seed[windowStart: windowStart + windowEnd]
        reverseChar = charWindow[::-1]
        seed = seed + reverseChar

        windowStart += 1
        windowEnd += 1
    start -= 1
    end -= 1
    return seed[start: end]


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()