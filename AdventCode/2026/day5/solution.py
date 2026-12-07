from itertools import chain, product
import re

def main():
    rawData = loadData('sample.txt')

    # answerP1 = solve1(rawData)
    answerP2 = solve2(rawData)

    print(answerP2)


# Constants
MAXDIGITS = 4
LIMIT = 10 ** MAXDIGITS
PRUNELIMIT = LIMIT * 10



def useButton(value, button):
    # Regex
    multiDivide = re.compile(r'[*/]')
    onlyNumber = re.compile(r'\[(\d+)\]')
    replacement = re.compile(r'\[(\d+)(->)(\d+)\]')
    octCheck = re.compile(r'oct')
    bkspCheck = re.compile(r'bksp')
    
    if onlyNumber.findall(button):
        button = button[1:-1]

        if value == 0:
            return int(button)
        else:
            return int(str(value) + button)

    elif multiDivide.findall(button):
        button = button[1:-1]
        oper = button[0]
        tempVal = int(button[1:])

        if oper == '*':
            return value * tempVal
        else:
            return value // tempVal

    elif octCheck.findall(button):
        return int(oct(value)[2:])

    elif bkspCheck.findall(button):
        return value // 10

    else:
        
        result = replacement.findall(button)

        return int(str(value).replace(result[0][0], result[0][2]))


def solve2(data):
    splitData = data[0].split(" ")

    tempCheck = []
    visited = set()
    unvisited = [([], 0)]

    while unvisited:
        path, value = unvisited.pop()

        if value >= PRUNELIMIT:
            return
        if len(path) > 0 and value < LIMIT:
            tempCheck.append(value)

        for btn in splitData:
            tempVal = useButton(value, btn)
            if 0 <= tempVal < PRUNELIMIT:
                tempPath = path + [btn]
                checkPath = (tuple(tempPath), tempVal)
                if checkPath not in visited:
                    visited.add(checkPath)
                    unvisited.append((tempPath, tempVal))

    print(tempCheck)    
    sortedSet = set(tempCheck)
    return sum(sortedSet)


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