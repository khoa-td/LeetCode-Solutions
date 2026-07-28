# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
        def gen_BST(low, high):
            if low > high:
                return [None]
            
            trees = []
            for root_val in range(low, high + 1):
                for left in gen_BST(low, root_val - 1):
                    for right in gen_BST(root_val + 1, high):
                        root = TreeNode(root_val)
                        root.left = left
                        root.right = right
                        trees.append(root)

            return trees
        
        return gen_BST(1, n)
        