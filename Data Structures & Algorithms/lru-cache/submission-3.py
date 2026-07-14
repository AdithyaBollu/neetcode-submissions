class Node:
    def __init__(self, key, value, left=None, right=None):
        self.key = key
        self.value = value
        self.next = left
        self.prev = right


class DoublyLinkedList:
    def __init__(self):
        self.head = Node(None,None)
        self.tail = Node(None,None)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def add(self, key, val):
        node = Node(key, val)

        self.tail.prev.next = node
        node.prev = self.tail.prev

        self.tail.prev = node
        node.next = self.tail
        return node
    
    def add_existing(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

        self.tail.prev.next = node
        node.prev = self.tail.prev
        self.tail.prev = node
        node.next = self.tail

        return node

    def removeLRU(self):
        node = self.head.next
        self.head.next = node.next
        node.next.prev = self.head
        key = node.key
        del node
        return key
    

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.dlist = DoublyLinkedList()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.dlist.add_existing(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value
            self.dlist.add_existing(self.cache[key])
        else:
            self.cache[key] = self.dlist.add(key, value)
        
            if len(self.cache) > self.capacity:
                del self.cache[self.dlist.removeLRU()]

        
