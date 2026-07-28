
class Solution:
    def gardenNoAdj(self, n: int, paths: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n + 1)]

        for u, v in paths:
            adj[u].append(v)
            adj[v].append(u)
        
        res = [0] * n

        for u in range(1, n + 1):
            if res[u - 1] != 0:
                continue
            check_flower = [False] * 5

            for v in adj[u]:
                check_flower[res[v - 1]] = True
            
            for i in range(1, 5):
                if check_flower[i] == False:
                    res[u - 1] = i
                    break
                    
        return res

