from solution import solve1, solve2, loadData

SAMPLE_DATA = loadData("sample.txt")

def test_solve_1():

    assert solve1(SAMPLE_DATA) == 4268
    # Input answer: 20445

def test_solve_2():
    assert solve2(SAMPLE_DATA) == 35332647