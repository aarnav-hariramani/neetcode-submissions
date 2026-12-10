# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
    
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = None
        start = slow.next
        slow.next = None

        while start:
            new = start.next
            start.next = prev
            prev = start
            start = new

        current = head

        while prev:
            next_normal = current.next
            next_reverse = prev.next

            current.next = prev
            prev.next = next_normal
            current = next_normal
            prev = next_reverse