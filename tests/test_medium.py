import importlib

from solutions.data_structures.binary_tree import build_tree

group_anagrams = importlib.import_module("solutions.medium.0049_group_anagrams").group_anagrams
top_k_frequent = importlib.import_module("solutions.medium.0347_top_k_frequent_elements").top_k_frequent
product_except_self = importlib.import_module("solutions.medium.0238_product_of_array_except_self").product_except_self
max_sub_array = importlib.import_module("solutions.medium.0053_maximum_subarray").max_sub_array
merge = importlib.import_module("solutions.medium.0056_merge_intervals").merge
length_of_longest_substring = importlib.import_module("solutions.medium.0003_longest_substring_without_repeating").length_of_longest_substring
three_sum = importlib.import_module("solutions.medium.0015_three_sum").three_sum
search_rotated = importlib.import_module("solutions.medium.0033_search_in_rotated_sorted_array").search_rotated
level_order = importlib.import_module("solutions.medium.0102_binary_tree_level_order").level_order
num_islands = importlib.import_module("solutions.medium.0200_number_of_islands").num_islands
rob = importlib.import_module("solutions.medium.0198_house_robber").rob
coin_change = importlib.import_module("solutions.medium.0322_coin_change").coin_change
LRUCache = importlib.import_module("solutions.medium.0146_lru_cache").LRUCache


def test_medium_arrays_and_intervals():
    groups = [sorted(g) for g in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])]
    assert sorted(groups) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]


def test_medium_window_pointers_bs():
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("") == 0
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_medium_trees_graphs_dp_design():
    assert level_order(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(grid) == 3
    assert rob([2, 7, 9, 3, 1]) == 12
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1

    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
