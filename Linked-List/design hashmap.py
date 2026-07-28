class ListNode:
    def __init__(self, key:int, val:int):
        self.key = key
        self.val = val
        self.next = None


class MyHashMap:

    def __init__(self):
        self.size = 1000
        self.buckets = [ListNode(-1,-1) for i in range(self.size)]    

    def put(self, key: int, value: int) -> None:
        index = key % 1000

        cur = self.buckets[index]

        while cur.next != None:
            if cur.next.key == key:
                cur.next.val = value
                return
            cur = cur.next
        term = ListNode(key, value)
        cur.next = term

    def get(self, key: int) -> int:
        index = key % 1000

        cur = self.buckets[index]

        while cur.next != None:
            if cur.next.key == key:
                return cur.next.val
            cur = cur.next
        return -1

    def remove(self, key: int) -> None:
        index = key % 1000

        cur = self.buckets[index]

        while cur.next != None:
            if cur.next.key == key:
                term = cur.next
                cur.next = cur.next.next
                del term
                return
            cur = cur.next


