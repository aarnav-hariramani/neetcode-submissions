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
            fast = fast.next.next
            slow = slow.next
        
        prev = None
        current = slow.next
        slow.next = None

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        while prev:
            node_after_head = head.next
            node_after_prev = prev.next

            head.next = prev
            prev.next = node_after_head

            head = node_after_head
            prev = node_after_prev
        