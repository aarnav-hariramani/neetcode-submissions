# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        number1 = l1
        number2 = l2

        dummy = ListNode()
        current = dummy

        remainder = 0

        while number1 or number2 or remainder:
            if number1:
                a = number1.val
            else:
                a = 0
            
            if number2:
                b = number2.val
            else:
                b = 0
            
            total = (a + b + remainder) % 10
            remainder = (a + b + remainder) // 10

            current.next = ListNode(total)
            current = current.next

            if number1:
                number1 = number1.next
            
            if number2:
                number2 = number2.next
        
        return dummy.next


