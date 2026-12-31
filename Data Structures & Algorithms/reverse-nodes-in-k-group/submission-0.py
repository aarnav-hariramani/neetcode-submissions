# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        def reverse_list(head):
            prev = None
            current = head

            while current:
                next_node = current.next
                current.next = prev
                prev = current
                current = next_node

        dummy = ListNode(next=head)

        group_end = dummy
        node_before = dummy

        group_start = head

        while True:
            for i in range(k):
                if group_end:
                    group_end = group_end.next
                    
            if not group_end:
                break

            next_group_start = group_end.next
            group_end.next = None
                
            reverse_list(group_start) 

            node_before.next = group_end
            group_start.next = next_group_start

            group_end = group_start
            node_before = group_start
            group_start = next_group_start
        
        return dummy.next
        



