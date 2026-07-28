# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        fast, tail = head, None
        len_ls = 0

        if head == None: return head

        while fast and fast.next:
            len_ls += 1
            if fast.next.next:
                tail = fast.next.next
            else:
                tail = fast.next
            fast = fast.next.next
        if fast:
            len_ls = 2 * len_ls + 1
        else:
            len_ls = 2 * len_ls
        
        k = k % len_ls
        if k == 0 : return head
        
        
        new_tail = head

        for _ in range(len_ls - k -1):
            new_tail = new_tail.next
        tail.next = head
        head = new_tail.next
        new_tail.next = None

        return head