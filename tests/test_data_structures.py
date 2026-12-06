import pytest

from solutions.data_structures.linked_list import SinglyLinkedList
from solutions.data_structures.min_heap import MinHeap
from solutions.data_structures.stack_queue import Queue, Stack
from solutions.data_structures.trie import Trie
from solutions.data_structures.union_find import UnionFind


def test_linked_list():
    ll = SinglyLinkedList()
    ll.append(2)
    ll.prepend(1)
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]


def test_stack_and_queue():
    s: Stack[int] = Stack()
    s.push(10)
    s.push(20)
    assert s.peek() == 20
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty()
    with pytest.raises(IndexError):
        s.pop()

    q: Queue[str] = Queue()
    q.enqueue("a")
    q.enqueue("b")
    assert q.dequeue() == "a"
    assert q.dequeue() == "b"
    assert q.is_empty()


def test_trie():
    t = Trie()
    t.insert("apple")
    assert t.search("apple") is True
    assert t.search("app") is False
    assert t.starts_with("app") is True


def test_union_find():
    uf = UnionFind(4)
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False
    assert uf.find(0) == uf.find(2)


def test_min_heap():
    h = MinHeap()
    for val in [5, 1, 3, 2]:
        h.push(val)
    assert h.peek() == 1
    assert [h.pop(), h.pop(), h.pop(), h.pop()] == [1, 2, 3, 5]
