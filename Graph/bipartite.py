from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        check = [-1] * n
        q = deque()
        
        for i in range(n):
            if check[i] == -1:
                q.append(i)
                check[i] = 0
                while q:
                    u = q.popleft()
                    

                    for v in graph[u]:
                        if check[v] == -1:
                            if check[u] == 0:
                                check[v] = 1
                            else:
                                check[v] = 0
                            q.append(v)
                        elif check[u] == check[v]:
                            return False
        
        return True
        
        