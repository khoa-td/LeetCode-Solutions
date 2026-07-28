class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()

        i = j = count = 0
        len_g = len(g)
        len_s = len(s)
        while i < len_g and j < len_s:
            if s[j] >= g[i] : 
                count += 1
                j += 1
                i += 1
            else:
                j += 1
        
        return count