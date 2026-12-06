from itertools import chain, product
import re
def main():
    rawData = loadData('input.txt')

    answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP1)


def solve2(data):
    return 2


# Note: Once solved look back at a solution involving a Trie
#   Larger vocabulary or longer sequences → a trie (or even a simple recursive matcher with memoization) avoids the combinatorial explosion entirely because you never generate invalid paths
def solve1(data):
    splitData = data[0].split(" ")

    combos = list(chain.from_iterable(product(splitData, repeat=i) for i in range(1,4)))
    combos = [list(x) for x in combos]

    # Regex
    multiDivide = re.compile(r'[*/]')
    onlyNumber = re.compile(r'\[(\d+)\]')
    replacement = re.compile(r'\[(\d+)(->)(\d+)\]')
    octCheck = re.compile(r'oct')
    bkspCheck = re.compile(r'bksp')

    tempCheck = []

    for combo in combos:
        tempNumber = '0'
       
        for item in combo:
            
            if onlyNumber.findall(item):
                item = item[1:-1]

                if tempNumber == '0':
                    tempNumber = str(item)
                else:
                    tempNumber += str(item)

            elif multiDivide.findall(item):
                item = item[1:-1]
                oper = item[0]
                value = int(item[1:])

                if oper == '*':
                    tempNumber = str(int(tempNumber) * value)
                else:
                    tempNumber = str(int(tempNumber) // value)

            elif octCheck.findall(item):
                tempNumber = str(oct(int(tempNumber))[2:])

            elif bkspCheck.findall(item):
                if len(tempNumber) == 1:
                    tempNumber = '0'
                else:
                    tempNumber = tempNumber[:-1]

            else:
                
                result = replacement.findall(item)

                tempNumber = tempNumber.replace(result[0][0], result[0][2])


        tempCheck.append(int(tempNumber))

    
    sortedSet = set(tempCheck)
    return sum(sortedSet)


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



if __name__ == "__main__":
    main()