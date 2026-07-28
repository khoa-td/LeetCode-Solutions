from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        res = 0
        check = [False] * n
        
        for i in range(n):
            if check[i] == False:
                q = deque()
                q.append(i)
                check[i] = True

                while q:
                    u = q.popleft()

                    for v in range(n):
                        if check[v] == False and isConnected[u][v] == 1:
                            check[v] = True
                            q.append(v)
                
                res += 1
        
        return res