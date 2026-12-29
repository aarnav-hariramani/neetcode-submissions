class ListNode:
    def __init__(self, value=0, key=0, next=None, prev=None):
        self.value = value
        self.next = next
        self.prev = prev
        
        self.key = key # only reason for this is because when you remove the oldest node, you remove by self.left.next, and you don't know how to map that to its key in the dict. You can easily remove it from the linked list by using the method that we created, but you cannot map that to its stored cache key and remove that without this attribute.

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity

        self.left = ListNode()
        self.right = ListNode()

        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self, node):
        previous_node = node.prev
        next_node = node.next

        previous_node.next = next_node
        next_node.prev = previous_node

    def insert_at_end(self, node):
        former_last_node = self.right.prev
        
        former_last_node.next = node
        node.prev = former_last_node

        node.next = self.right
        self.right.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert_at_end(self.cache[key])

            return self.cache[key].value

        return -1

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.cache[key].value = value
            self.remove(self.cache[key])
            self.insert_at_end(self.cache[key])

        else:
            self.cache[key] = ListNode(value, key)
            self.insert_at_end(self.cache[key])

            if len(self.cache) > self.capacity:
                del self.cache[self.left.next.key]
                self.remove(self.left.next)
