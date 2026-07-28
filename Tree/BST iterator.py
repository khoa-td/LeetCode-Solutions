# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.nums = []

        def inorder(root):
            nonlocal self.nums
            if not root:
                return
            
            inorder(root.left)
            self.nums.append(root.val)
            inorder(root.right)
        
        inorder(root)
        self.iter = -1

    def next(self) -> int:
        if self.hasNext() == True:
            self.iter += 1
            return self.nums[self.iter]

    def hasNext(self) -> bool:
        term = self.iter
        term += 1

        if term < len(self.nums):
            return True
        
        return False


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()