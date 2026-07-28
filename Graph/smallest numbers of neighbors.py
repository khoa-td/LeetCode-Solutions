import heapq
class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        adj = [[] for _ in range(n)]
        weight = {}

        for u, v, w in edges:
            adj[u].append((w, v))
            adj[v].append((w, u))

            
        
        def get_reaches(start) -> int:
            dist = [float('inf')] * n
            dist[start] = 0


            min_heap = [(0, start)]

            while min_heap:
                cur_dist, u = heapq.heappop(min_heap)
                
                if cur_dist > dist[u]:
                    continue

                for w, v in adj[u]:
                    if dist[u] + w < dist[v]:
                        dist[v] = dist[u] + w
                        heapq.heappush( min_heap, (dist[v], v))
            
            count = -1
            for x in dist:
                if x <= distanceThreshold:
                    count += 1
            
            return count
        
        pos = -1
        min_val = 101
        for i in range(n):
            term = get_reaches(i)
            if term <= min_val:
                min_val = term
                pos = i
        
        return pos
