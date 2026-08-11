class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suffixSum = [0] * n
        suffixSum[n - 1] = piles[n - 1]

        for i in range(n - 2, -1, -1):
            suffixSum[i] = suffixSum[i + 1] + piles[i]
        
        dp = [[0 for _ in range(n + 1)] for _ in range(n + 1)]


        for i in range(n - 1, -1, -1):
            for M in range(1, n + 1):
                if 2 * M >= n - i:
                    dp[i][M] = suffixSum[i]
            
                else:
                    term = 0
                    for x in range(1, 2 * M + 1):
                        term = max(term, suffixSum[i] - dp[i + x][max(M, x)])
                    
                    dp[i][M] = term
        
        return dp[0][1]