# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        min_res = float('inf')
        prev = None

        def inorder(root):
            nonlocal min_res, prev

            if root == None:
                return
            
            inorder(root.left)
            if prev != None:
                if abs(root.val - prev.val) < min_res:
                    min_res = abs(root.val - prev.val)

            prev = root
            inorder(root.right)
        
        inorder(root)
        return min_res