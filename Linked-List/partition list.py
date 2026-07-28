# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        less_dummy = ListNode(0)
        greater_dummy = ListNode(0)
        tail_less = less_dummy
        tail_greater = greater_dummy

        cur = head
        while cur:
            if cur.val < x:
                tail_less.next = cur
                tail_less = tail_less.next
            else:
                tail_greater.next = cur
                tail_greater = tail_greater.next
            cur = cur.next

        tail_greater.next = None        # cut the tail
        tail_less.next = greater_dummy.next  # connect two lists

        return less_dummy.next
