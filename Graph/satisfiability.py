class Solution:
    def equationsPossible(self, equations: List[str]) -> bool:
        
        parent = {chr(i) : chr(i) for i in range(97, 123)}

        def find(x : str) -> str:
            if parent[x] != x:
                parent[x] = find(parent[x])
            
            return parent[x]
        
        def union(x, y) -> bool:
            rx, ry = find(x), find(y)
            if rx == ry:
                return False
            
            parent[rx] = ry
            return True
        
        
        for x, check, u, y in equations:
            if check == '=':
                union(x, y)
        
        for x, check, u, y in equations:
            if check == '!':
                if find(x) == find(y):
                    return False
                
        
        return True