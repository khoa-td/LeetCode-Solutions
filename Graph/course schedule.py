from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:


        adj = [[] for _ in range(numCourses)]
        indeg = [0] * numCourses

        for u,v in prerequisites:
            adj[v].append(u)
            indeg[u] += 1
        
        q = deque()

        for i in range(numCourses):
            if indeg[i] == 0:
                q.append(i)
        count = 0
        while q:
            term = q.popleft()
            count += 1

            for v in adj[term]:
                indeg[v] -= 1

                if indeg[v] == 0:
                    q.append(v)

        
        return count == numCourses
            


        
        

        
                    

            