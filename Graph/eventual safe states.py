class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        check = [0] * n

        def dfs(u) -> bool:
            if check[u] == 1:
                return False
            if check[u] == 2:
                return True
            
            check[u] = 1

            for v in graph[u]:
                if dfs(v) == False:
                    return False
            check[u] = 2
            return True
        res = []
        for u in range(n):
            if dfs(u) == True:
                res.append(u)
        
        return res
                

        
        
        