# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        pos1 = pos2 = prev = None

        def inorder(root):
            nonlocal pos1, pos2, prev
            if not root:
                return
            
            inorder(root.left)
            if prev == None:
                prev = root
            else:
                if root.val < prev.val:
                    if pos1 == None:
                        pos1 = prev
                        pos2 = root
                    else:
                        pos2 = root
                prev = root
            inorder(root.right)
        
        inorder(root)
        pos1.val, pos2.val = pos2.val, pos1.val
        