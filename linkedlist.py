"""
linkedlist.py

Demo: Merge K Sorted Linked Lists (Flatten + Sort approach)

This file recreates the LeetCode environment locally by defining:
- ListNode (singly-linked list node)
- helper functions to convert between Python lists and linked lists
- a Solution.mergeKLists implementation
- a main() entry point with hardcoded test cases
py linkedlist.py
Author: (your name)
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class ListNode:
    """
    A node in a singly-linked list.

    Attributes:
        val: The value stored in the node.
        next: Reference to the next node (or None if this is the last node).
    """
    val: int = 0
    next: Optional["ListNode"] = None


class Solution:
    """
    Provides linked list algorithms.
    """

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        """
        Merge k sorted linked lists into one sorted linked list.

        Strategy:
        - Collect all node values from all lists into an array.
        - Sort the array.
        - Rebuild a new linked list from the sorted values.

        Time Complexity:
            Let N be the total number of nodes across all lists.
            Collect: O(N)
            Sort:    O(N log N)
            Build:   O(N)

        Space Complexity:
            O(N) for the array of values and the new linked list.

        Args:
            lists: A list of head nodes, where each linked list is sorted ascending.

        Returns:
            The head of a new sorted linked list containing all values.
        """
        values: List[int] = []

        # Collect all values.
        for head in lists:
            current = head
            while current is not None:
                values.append(current.val)
                current = current.next

        # If no values, return empty list.
        if not values:
            return None

        values.sort()

        # Rebuild linked list from sorted values.
        dummy = ListNode(0)
        tail = dummy
        for x in values:
            tail.next = ListNode(x)
            tail = tail.next

        return dummy.next


def build_linked_list(items: List[int]) -> Optional[ListNode]:
    """
    Convert a Python list into a linked list.

    Args:
        items: List of integers.

    Returns:
        Head of the linked list, or None if items is empty.
    """
    dummy = ListNode(0)
    tail = dummy
    for x in items:
        tail.next = ListNode(x)
        tail = tail.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    """
    Convert a linked list into a Python list (for easy printing/testing).

    Args:
        head: Head node of the linked list.

    Returns:
        A list of node values in order.
    """
    out: List[int] = []
    current = head
    while current is not None:
        out.append(current.val)
        current = current.next
    return out


def main() -> None:
    """
    Local test harness for mergeKLists.
    """
    # Hardcoded test case (same as LeetCode example).
    lists_data = [[1, 4, 5], [1, 3, 4], [2, 6]]
    lists = [build_linked_list(x) for x in lists_data]

    result_head = Solution().mergeKLists(lists)
    print("Input lists:", lists_data)
    print("Merged output:", linked_list_to_list(result_head))

    # Additional quick checks.
    lists_data2: List[List[int]] = []
    lists2 = [build_linked_list(x) for x in lists_data2]
    result2 = Solution().mergeKLists(lists2)
    print("\nInput lists:", lists_data2)
    print("Merged output:", linked_list_to_list(result2))

    lists_data3 = [[]]
    lists3 = [build_linked_list(x) for x in lists_data3]
    result3 = Solution().mergeKLists(lists3)
    print("\nInput lists:", lists_data3)
    print("Merged output:", linked_list_to_list(result3))


if __name__ == "__main__":
    main()
