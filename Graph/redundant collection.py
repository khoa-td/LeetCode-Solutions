class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = [i for i in range(n + 1)]

        def find(x) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            
            return parent[x]
        
        def union(x, y) -> bool:
            root_x, root_y = find(x), find(y)

            if root_x == root_y:
                return False
            
            parent[root_x] = root_y
            return True
        
        for u, v in edges:
            if union(u, v) == False:
                return [u, v]