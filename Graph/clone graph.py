"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if not node:
            return None
        old_to_new = {}

        def DFS(old_node) -> Optional[Node]:
            nonlocal old_to_new
            if old_node in old_to_new:
                return old_to_new[old_node]
            
            new_node = Node(old_node.val)
            old_to_new[old_node] = new_node

            for nb in old_node.neighbors:

                new_node.neighbors.append(DFS(nb))
            
            return new_node
        
        return DFS(node)
                    
            

                