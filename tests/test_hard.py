import importlib

from solutions.data_structures.binary_tree import build_tree

trap = importlib.import_module("solutions.hard.0042_trapping_rain_water").trap
min_window = importlib.import_module("solutions.hard.0076_minimum_window_substring").min_window
max_path_sum = importlib.import_module("solutions.hard.0124_binary_tree_max_path_sum").max_path_sum
MedianFinder = importlib.import_module("solutions.hard.0295_find_median_from_data_stream").MedianFinder


def test_hard_suite():
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([]) == 0

    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "aa") == ""

    assert max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42

    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
