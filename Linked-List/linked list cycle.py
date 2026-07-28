
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        turtle = head
        rabbit = head

        while(turtle != None and rabbit != None):
            turtle = turtle.next
            if rabbit.next == None:return False
            rabbit = rabbit.next.next

            if turtle == rabbit: return True
        return False