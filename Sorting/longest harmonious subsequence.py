class Solution:
    def findLHS(self, nums: List[int]) -> int:
        num_set = list(set(nums))
        num_set.sort()

        res = 0

        for i in range(len(num_set) - 1):
            if num_set[i + 1] - num_set[i] == 1:
                res = max(res, nums.count(num_set[i + 1]) + nums.count(num_set[i]))
        
        return res

        