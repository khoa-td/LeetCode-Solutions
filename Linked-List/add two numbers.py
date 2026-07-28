
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1, cur2 = l1, l2
        head = tail = None
        term = 0
        while cur1 != None or cur2 != None:
            if cur1 == None:
                term = cur2.val + term
                cur2 = cur2.next
            elif cur2 == None:
                term = cur1.val + term
                cur1 = cur1.next
            
            else:
                term = cur1.val + cur2.val + term
                cur1 = cur1.next
                cur2 = cur2.next
            new_node = ListNode(term % 10)
            if head == None:
                head = tail = new_node
            else:
                tail.next = new_node
                tail = new_node
            term = term // 10
        if term > 0:
            tail.next = ListNode(term)
        return head       

            
        