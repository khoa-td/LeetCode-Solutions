class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        n = len(nums)
        val = nums[0]
        

        for i in range(1, n):
            if nums[i] == nums[i - 1] + 1:
                val += nums[i]
            else:
                break
        nums_set = set(nums)

        max_ele = max(nums)

        if val > max_ele:
            return val
        else:
            for x in range(val, max_ele):
                if x not in nums_set:
                    return x
            return max_ele + 1

            
