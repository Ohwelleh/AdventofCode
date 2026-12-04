from solution import solve1, solve2, loadData

SAMPLE_DATA = loadData("sample.txt")
SAMPLE_DATA2 = loadData("sample2.txt")

def test_solve_1():

    assert solve1(SAMPLE_DATA) == 13

def test_solve_2():
    assert solve2(SAMPLE_DATA2) == 16