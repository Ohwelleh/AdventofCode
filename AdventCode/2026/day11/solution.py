import re
def main():
    rawData = loadData('input.txt')
    answerP1 = solve1(rawData)
    answerP2 = solve2(2026, parse(rawData))

    print(answerP2)


def parse(text):
    prog = []
    for line in text:                   
        rhs = line.split('=', 1)[1].strip()
        cond = None
        if ' if ' in rhs:
            rhs, c = rhs.split(' if ')
            _, sign, val = c.split()
            cond = (sign, int(val))
        a, op, b = rhs.split()
        if b == 'acc':                       # N - acc
            prog.append(('flip', int(a), cond))
        else:                                # acc + c
            prog.append(('add', int(b), cond))
    return prog

def merge(iv):
    iv.sort()
    out = []
    for lo, hi in iv:
        if out and lo <= out[-1][1] + 1:
            if hi > out[-1][1]:
                out[-1] = (out[-1][0], hi)
        else:
            out.append((lo, hi))
    return out

def solve2(target, prog):
    ivs = [(target, target)]                  # inclusive (lo, hi) ranges
    for kind, k, cond in reversed(prog):
        nxt = []
        for lo, hi in ivs:
            # step skipped: values where the condition is false stay unchanged
            if cond is not None:
                sign, val = cond
                a, b = (lo, min(hi, val)) if sign == '>' else (max(lo, val), hi)
                if a <= b:
                    nxt.append((a, b))
            # step taken: invert it, then the condition must hold on the input
            if kind == 'flip':
                a, b = k - hi, k - lo         # reflecting reverses the interval
            else:
                a, b = lo - k, hi - k
            if cond is not None:
                sign, val = cond
                if sign == '>':
                    a = max(a, val + 1)
                else:
                    b = min(b, val - 1)
            if a <= b:
                nxt.append((a, b))
        ivs = merge(nxt)
    return sum(hi - lo + 1 for lo, hi in ivs)




def solve1(data):
    acc = Accumulator(2026)

    ifGroup = re.compile(r"=(.*)if.*([<>]).(-?\d+)")
    mathGroup = re.compile(r"=(.*)")
    
    for x in data:

        res = ifGroup.findall(x)
        if res:
        
            maths = res[0][0].strip().split(" ")
            comapreSign = res[0][1]
            value = int(res[0][2])
        
            if acc.comparison(value, comapreSign):
                acc.acummulator_math(maths)

        else:
            rawMaths = mathGroup.findall(x)
            maths = rawMaths[0].strip().split(" ")
            acc.acummulator_math(maths)

        

    return acc.accumulator


def loadData(data: str) -> list[str]:
    with open(data, 'r') as f:
        lines = f.readlines()

    linesData = lines[:-1] if lines[-1] == "" else lines
    rawData = [line_item.replace("\n", "") for line_item in linesData]

    return rawData



class Accumulator:
    def __init__(self, itemNumber: int = 1):
        self.accumulator = itemNumber

    def acummulator_math(self, instruction: str):

        if instruction[2] == 'acc':
            self.accumulator = int(instruction[0]) - self.accumulator
        else:
            self.accumulator += int(instruction[2])

    def comparison(self, value: int, compareSign: str) -> bool:
        if compareSign == '>':
            return self.accumulator > value
        else:
            return self.accumulator < value
        




if __name__ == "__main__":
    main()