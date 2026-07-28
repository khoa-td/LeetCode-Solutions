class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        n = len(graph)
        res = []

        def DFS(u, path):
            path.append(u)
            if u == n - 1:
                res.append(path[:])
                path.pop()
                return
            
            for v in graph[u]:
                DFS(v, path)
            path.pop()
            return
        DFS(0, [])
        return res