# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return

        slow = fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        right = slow.next
        slow.next = None

        prev = None

        while right:
            temp = right.next
            right.next = prev
            prev = right
            right = temp

        left = head
        right = prev

        while right:
            next_left = left.next
            next_right = right.next

            left.next = right
            right.next = next_left

            right = next_right
            left = next_left

        return
