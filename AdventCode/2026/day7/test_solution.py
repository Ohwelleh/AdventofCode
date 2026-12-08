from solution import solve1, solve2, loadData

SAMPLE_DATA = loadData("sample.txt")

def test_solve_1():

    assert solve1(SAMPLE_DATA) == (10185,13797)

def test_solve_2():
    assert solve2(SAMPLE_DATA) == 2