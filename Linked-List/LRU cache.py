class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.cache = {}

        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)

        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove(self, node: Node) -> None:
        pre_node = node.prev
        next_node = node.next

        pre_node.next = next_node
        next_node.prev = pre_node

        node.prev = None
        node.next = None
    
    def _insert(self, node: Node) -> None:
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            cur = self.cache[key]
            self._remove(cur)
            self._insert(cur)
            return cur.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            cur = self.cache[key]
            cur.val = value

            self._remove(cur)
            self._insert(cur)

            return
        
        if len(self.cache) >= self.size:
            term = self.head.next
            self._remove(term)

            del self.cache[term.key]
        
        cur = Node(key, value)
        self._insert(cur)
        self.cache[cur.key] = cur


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)