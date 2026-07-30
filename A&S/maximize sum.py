class Solution:
    def largestSumAfterKNegations(self, nums: List[int], k: int) -> int:
        nums.sort()
        pos = -1
        min_val = float('inf')
        for i in range(len(nums)):
            if nums[i] < 0 and k > 0:
                nums[i] = -nums[i]
                
                k -= 1
                pos = i + 1
            if nums[i] < min_val:min_val = nums[i]
        
        if k % 2 == 0:
            return sum(nums)
        if pos != len(nums):
            return sum(nums) - 2 * min(min_val, nums[pos])
        
        return sum(nums) - 2 * min_val
            