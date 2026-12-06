"""Educational Singly Linked List implementation."""
from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


class SinglyLinkedList:
    """Singly linked list supporting O(1) prepend and O(n) append/search."""

    def __init__(self) -> None:
        self.head: ListNode | None = None

    def prepend(self, val: int) -> None:
        self.head = ListNode(val, self.head)

    def append(self, val: int) -> None:
        new_node = ListNode(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def to_list(self) -> list[int]:
        res: list[int] = []
        curr = self.head
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res
