import re


def main():
    rawData = loadData('input.txt')

    # answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP2)


def solve2(data):
    code = "".join(data)
    codeLen = len(code)
    total = 0

    for ptrDist in range(1, codeLen + 1):
        validPtrDist = True

        for ptr1 in range(codeLen):
            if code[ptr1] == '?': continue

            for ptr2 in range(ptr1 + 1, codeLen):
                if ptr2 % ptrDist == ptr1 % ptrDist and code[ptr2] != '?' and code[ptr2] != code[ptr1]:
                    validPtrDist = False
                    break

            if not validPtrDist:
                break

        if validPtrDist:
            total = ptrDist
            break

    return total


def solve1(data):

    total = 0

    for code in data:
        codeLen = len(code)

        for ptrDist in range(1, codeLen + 1):
            validPtrDist = True

            for ptr1 in range(codeLen):
                if code[ptr1] == '?': continue

                for ptr2 in range(ptr1 + 1, codeLen):
                    if ptr2 % ptrDist == ptr1 % ptrDist and code[ptr2] != '?' and code[ptr2] != code[ptr1]:
                        validPtrDist = False
                        break

                if not validPtrDist:
                    break

            if validPtrDist:
                total += ptrDist
                break

    return total

def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()