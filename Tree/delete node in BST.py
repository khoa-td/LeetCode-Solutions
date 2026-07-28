# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        if root.val < key:
            root.right = self.deleteNode(root.right, key)
        elif root.val > key:
            root.left = self.deleteNode(root.left, key)
        else:
            if root.left == None:
                root = root.right
                
            elif root.right == None:
                root = root.left
                
            else:
                par, cur = root, root.right
                while cur.left:
                    par = cur
                    cur = cur.left
                root.val = cur.val
                if par == root:
                    root.right = cur.right
                else:
                    par.left = cur.right

        return root
             
         
        
        