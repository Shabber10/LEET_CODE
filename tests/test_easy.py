import importlib

from solutions.data_structures.binary_tree import build_tree
from solutions.data_structures.linked_list import SinglyLinkedList

contains_duplicate = importlib.import_module("solutions.easy.0217_contains_duplicate").contains_duplicate
is_anagram = importlib.import_module("solutions.easy.0242_valid_anagram").is_anagram
two_sum = importlib.import_module("solutions.easy.0001_two_sum").two_sum
max_profit = importlib.import_module("solutions.easy.0121_best_time_to_buy_and_sell_stock").max_profit
move_zeroes = importlib.import_module("solutions.easy.0283_move_zeroes").move_zeroes
is_palindrome = importlib.import_module("solutions.easy.0125_valid_palindrome").is_palindrome
is_valid = importlib.import_module("solutions.easy.0020_valid_parentheses").is_valid
search = importlib.import_module("solutions.easy.0704_binary_search").search
reverse_list = importlib.import_module("solutions.easy.0206_reverse_linked_list").reverse_list
climb_stairs = importlib.import_module("solutions.easy.0070_climbing_stairs").climb_stairs
invert_tree = importlib.import_module("solutions.easy.0226_invert_binary_tree").invert_tree
max_depth = importlib.import_module("solutions.easy.0104_maximum_depth_of_binary_tree").max_depth
single_number = importlib.import_module("solutions.easy.0136_single_number").single_number


def test_easy_array_and_hash():
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([]) is False

    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False

    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]

    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0

    arr = [0, 1, 0, 3, 12]
    move_zeroes(arr)
    assert arr == [1, 3, 12, 0, 0]


def test_easy_pointers_stack_bs_dp_bit():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False

    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("]") is False

    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1

    assert climb_stairs(1) == 1
    assert climb_stairs(5) == 8

    assert single_number([4, 1, 2, 1, 2]) == 4


def test_easy_linked_list_and_trees():
    ll = SinglyLinkedList()
    for v in [1, 2, 3]:
        ll.append(v)
    rev = reverse_list(ll.head)
    vals = []
    while rev:
        vals.append(rev.val)
        rev = rev.next
    assert vals == [3, 2, 1]

    tree = build_tree([3, 9, 20, None, None, 15, 7])
    assert max_depth(tree) == 3
    inv = invert_tree(build_tree([2, 1, 3]))
    assert inv is not None and inv.left.val == 3 and inv.right.val == 1
