from collections import deque
class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]

        for u, v in invocations:
            adj[u].append(v)
        
        check = [False] * n

        q = deque()
        q.append(k)
        while q:
            u = q.popleft()
            check[u] = True

            for v in adj[u]:
                if check[v] == False:
                    check[v] = True
                    q.append(v)
        
        res = set(i for i in range(n))
        for u in range(n):
            if check[u] == False:
                for v in adj[u]:
                    if check[v] == True:
                        return [i for i in range(n)]
            else:
                res.remove(u)
        
        return list(res)
                

        

