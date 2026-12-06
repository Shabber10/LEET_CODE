"""206. Reverse Linked List (Easy)"""

from solutions.data_structures.linked_list import ListNode


def reverse_list(head: ListNode | None) -> ListNode | None:
    """
    Reverse a singly linked list iteratively.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    prev: ListNode | None = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
