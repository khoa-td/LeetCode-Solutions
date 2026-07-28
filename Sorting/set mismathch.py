class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        duplicate = missing = -1
        seen = set()

        for x in nums:
            if x not in seen:
                seen.add(x)
            else:
                duplicate = x
        
        for i in range(1, len(nums) + 1):
            if i not in seen:
                missing = i
        
        return [duplicate, missing]

        

        
            