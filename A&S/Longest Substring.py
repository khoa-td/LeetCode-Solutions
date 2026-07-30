class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        check = set()

        max_res, term = 0, 0

        l, r = 0, 0
        n = len(s)

        while r < n:
            if s[r] not in check:
                check.add(s[r])
                r += 1
            else:
                
                while l < n:
                    check.remove(s[l])
                    if s[l] == s[r]:
                        l += 1
                        check.add(s[l])
                        break
                    l += 1
                check.add(s[r])
                r += 1
            max_res = max(max_res, r - l)
        
        return max_res