"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        current = head
        kv = {}

        while current:
            kv[current] = Node(current.val, None, None)
            current = current.next

        for key in kv:
            kv[key].next = kv.get(key.next)
            kv[key].random = kv.get(key.random)
        
        return kv.get(head)
        
