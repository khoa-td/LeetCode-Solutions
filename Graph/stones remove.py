from collections import deque
from collections import defaultdict
class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        parent = {}

        def find(u):
            if u not in parent:
                parent[u] = u
            if parent[u] != u:
                parent[u] = find(parent[u])
            
            return parent[u]
        
        def union(u, v):
            ru, rv = find(u), find(v)

            parent[ru] = rv
        
        for x, y in stones:
            union(('r', x), ('c', y))
        
        roots = set()
        for x, y in stones:
            roots.add(find(('r', x)))
        
        return len(stones) - len(roots)
