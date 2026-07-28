# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(-1)
        dummy.next = head

        count = 0

        cur = head
        new_head, new_tail, term = None, None, None
        while cur:
            count += 1
            if count == left - 1:
                term = cur
            if count == left:
                new_head = cur
            if count == right:
                new_tail = cur
                break
            cur = cur.next
        prev = new_tail.next
        new_tail.next = None
        curr = term_next = new_head

        while curr != new_tail.next and curr:
            term_next = curr.next
            curr.next = prev
            prev = curr
            curr = term_next
        if left == 1:
            return prev
        else:
            term.next = prev
        return dummy.next