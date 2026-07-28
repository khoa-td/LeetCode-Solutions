# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        greater = 0

        def re_inorder(root):
            nonlocal greater
            if not root:
                return
            
            re_inorder(root.right)
            root.val += greater
            greater = root.val

            re_inorder(root.left)

        re_inorder(root)

        return root

        