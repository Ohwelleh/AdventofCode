from solution import solve1, solve2, loadData
import numpy as np


SAMPLE_DATA = loadData("sample.txt")

# def test_solve_1():
#     pass
#     rawData1 = [list(char) for char in SAMPLE_DATA]
#     rawData1 = np.array(rawData1)
#     assert solve1(rawData1.copy()) == 1853455

def test_solve_2():
    rawData1 = [list(char) for char in SAMPLE_DATA]
    rawData1 = np.array(rawData1)
    assert solve2(rawData1.copy()) == 2663193