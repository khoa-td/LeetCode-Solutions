# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        prev = None
        check = True

        def inorder(root):
            nonlocal check,prev
            if not root:
                return
            
            inorder(root.left)

            if prev == None:
                prev = root
            
            else:
                if root.val <= prev.val:
                    check = False
                prev = root

            inorder(root.right)
        inorder(root)

        return check