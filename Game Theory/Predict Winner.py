class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        if n % 2 == 0:
            return True
        
        memo = {}

        def dp(i : int, j : int) -> int:
            if i == j:
                return nums[i]
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            left = nums[i] - dp(i + 1, j)
            right = nums[j] - dp(i, j - 1)

            memo[(i, j)] = max(left, right)

            return memo[(i, j)]
        
        return dp(0, n - 1) >= 0