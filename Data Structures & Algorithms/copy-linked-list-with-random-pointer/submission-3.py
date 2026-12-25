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
            kv[current] = Node(x=current.val)
            current = current.next
        
        for original_node, node_copy in kv.items():
            node_copy.next = kv.get(original_node.next)
            node_copy.random = kv.get(original_node.random)

        return kv.get(head)