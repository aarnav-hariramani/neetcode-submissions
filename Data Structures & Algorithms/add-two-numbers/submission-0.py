# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        number1 = ''
        number2 = ''

        head1, head2 = l1, l2
        current1, current2 = head1, head2

        while current1:
            number1 += str(current1.val)
            current1 = current1.next

        while current2:
            number2 += str(current2.val)
            current2 = current2.next
        
        s = str(int(number1[::-1]) + int(number2[::-1]))[::-1]

        dummy = ListNode()
        tail = dummy
        
        for i in range(len(s)):
            tail.next = ListNode(int(s[i]))
            tail = tail.next
    
        return dummy.next