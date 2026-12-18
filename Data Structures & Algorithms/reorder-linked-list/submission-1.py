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
        mid = slow
        slow = slow.next
        mid.next = None

        while slow:
            final = slow.next
            slow.next = prev
            prev = slow
            slow = final
        
        current = head

        while prev:
            next_normal = current.next
            next_reverse = prev.next
        
            current.next = prev
            prev.next = next_normal
            prev = next_reverse
            current = next_normal
        