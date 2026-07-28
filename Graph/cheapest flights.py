import heapq
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]
        weight = {}

        for u, v, w in flights:
            adj[u].append(v)
            weight[(u, v)] = w
        
        max_stops = [-1] * n

        pq = []

        heapq.heappush(pq, (0, src, k + 1))

        while pq:
            cost, u, stops_remain = heapq.heappop(pq)
            if u == dst:
                return cost
            
            if stops_remain == 0 or stops_remain <= max_stops[u]:
                continue
            else:
                max_stops[u] = stops_remain
                
                for v in adj[u]:
                    heapq.heappush(pq, (cost + weight[(u, v)], v, stops_remain - 1))
        
        return -1


        