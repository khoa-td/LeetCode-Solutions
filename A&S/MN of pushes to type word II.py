class Solution:
    def minimumPushes(self, word: str) -> int:
        fre = {}
        for x in word:
            fre[x] = fre.get(x, 0) + 1
        
        counts = sorted(fre.values(), reverse = True)

        check = 0
        res = 0
        for x in counts:
            res += (check // 8 + 1) * x
            check += 1
        
        return res
                    