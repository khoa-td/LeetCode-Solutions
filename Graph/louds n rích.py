class Solution:
    def loudAndRich(self, richer: List[List[int]], quiet: List[int]) -> List[int]:
        n = len(quiet)
        adj = [[] for _ in range(n)]
        ans = [-1] * n # ans[i] lưu kết quả của người thứ i


        for u, v in richer:
            adj[v].append(u)
        
        def dfs(u):
            if ans[u] != -1:
                return ans[u]
            
            best_person, min_quiet = u, quiet[u]

            for v in adj[u]:
                term = dfs(v)
                if quiet[term] < min_quiet:
                    min_quiet = quiet[term]
                    best_person = term
                    
            ans[u] = best_person
            return ans[u]

        
        for u in range(n):
            dfs(u)
        
        return ans
            
