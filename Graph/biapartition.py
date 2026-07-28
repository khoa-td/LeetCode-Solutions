from collections import deque
class Solution:
    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        adj = [[] for _ in range(n + 1)]
        color = [0] * (n + 1)

        for u, v in dislikes:
            adj[u].append(v)
            adj[v].append(u)
        
        q = deque()

        for i in range(1, n + 1):
            if color[i] == 0:
                q.append(i)
                color[i] = 1
                while q:
                    u = q.popleft()

                    for v in adj[u]:
                        if color[v] == color[u]:
                            return False
                        if color[v] == 0:
                            if color[u] == 1:
                                color[v] = -1
                            else:
                                color[v] = 1
                            q.append(v)

        return True 
        
