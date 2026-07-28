# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        def inorder(root, k) -> int:
            nonlocal count
            if not root:
                return None
            
            term_left = inorder(root.left, k)
            if term_left is not None:
                return term_left
            
            count += 1
            if count == k:
                return root.val
            
            return inorder(root.right, k)
            
        
        return inorder(root, k)
