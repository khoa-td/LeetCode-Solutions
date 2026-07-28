# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def pre_order(root):
            if not root:
                res.append("N")
                return
            
            res.append(str(root.val))
            pre_order(root.left)
            pre_order(root.right)
        
        pre_order(root)
        return ",".join(res)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = iter(data.split(","))

        def build() -> Optional[TreeNode]:
            val = next(vals)

            if val == "N":
                return None
            
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()

            return node


        return build()        

# Your Codec object will be instantiated and called as such:
# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# tree = ser.serialize(root)
# ans = deser.deserialize(tree)
# return ans