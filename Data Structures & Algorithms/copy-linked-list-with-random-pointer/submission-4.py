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

        kv = {}

        current = head

        while current:
            kv[current] = Node(current.val)
            current = current.next

        for value in kv:
            kv[value].next = kv.get(value.next)
            kv[value].random = kv.get(value.random)

        return kv.get(head)
