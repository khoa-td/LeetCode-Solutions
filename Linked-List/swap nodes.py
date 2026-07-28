
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-1)
        dummy.next = head

        cur = dummy
        while cur and cur.next and cur.next.next:
            term = cur.next.next
            prev = cur.next

            cur.next = cur.next.next
            prev.next = term.next
            term.next = prev

            cur = prev
        
        return dummy.next