class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        check = set(nums)
        sml, bg = 101, 0

        for x in nums:
            if x < sml:
                sml = x
            if x > bg:
                bg = x
        
        res = []
        for i in range(sml, bg + 1):
            if i not in check:
                res.append(i)
        
        return res