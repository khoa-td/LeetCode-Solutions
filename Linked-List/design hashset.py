class ListNode:
    def __init__(self, key:int):
        self.val = key
        self.next = None

class MyHashSet:
    
    def __init__(self):
        self.size = 1000

        self.buckets = [ListNode(-1) for i in range(self.size)]


    def add(self, key: int) -> None:
        index = key % 1000
        curr = self.buckets[index]

        while curr.next != None:
            if curr.next.val == key : return
            curr = curr.next

        term = ListNode(key)
        curr.next = term

    def remove(self, key: int) -> None:
        index = key % 1000

        curr = self.buckets[index]

        while(curr.next != None):
            if(curr.next.val == key):
                term = curr.next
                curr.next = curr.next.next
                del term

                return
            curr = curr.next

    def contains(self, key: int) -> bool:
        index = key % 1000

        cur = self.buckets[index]

        while(cur != None):
            if cur.val == key : return True
            cur = cur.next
        return False


