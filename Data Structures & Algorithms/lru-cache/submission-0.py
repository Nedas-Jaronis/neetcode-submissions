class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        left = node.prev
        right = node.next
        left.next = right
        right.prev = left
    
    def insert(self, node):
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        
        return node.val 


    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            node = Node(key, value)
            self.insert(node)
            self.cache[key] = node
        else:
            node = self.cache[key]
            self.remove(node)
            newNode = Node(key, value)
            self.insert(newNode)
            self.cache[key] = newNode
        if len(self.cache) > self.capacity:
            node = self.left.next
            self.remove(node)
            del self.cache[node.key]
        
        
