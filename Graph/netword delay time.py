import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        wei = {}

        for u, v, w in times:
            adj[u].append(v)
            wei[(u, v)] = w
        
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        check = [False] * (n + 1)
        min_heap = [(0, k)]

        while min_heap:
            d, u = heapq.heappop(min_heap)
            if check[u] == True or dist[u] < d:
                continue
            check[u] = True
            for v in adj[u]:
                if check[v] == False and d + wei[(u, v)] < dist[v]:
                    dist[v] = d + wei[(u, v)]
                    heapq.heappush(min_heap, (dist[v], v))

        res = 0
        for i in range(1, n + 1):
            if dist[i] == float('inf'):
                return -1
            res = max(res, dist[i])
        
        return res



        
