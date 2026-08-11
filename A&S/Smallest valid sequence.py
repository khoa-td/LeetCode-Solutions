class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n = len(word1)
        m = len(word2)

        matchSuffix = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            L = matchSuffix[i + 1]

            k = m - 1 - L
            if k >= 0 and word1[i] == word2[k]:
                matchSuffix[i] = L + 1
            else:
                matchSuffix[i] = L
        
        res = []
        j = 0
        changed = False

        for i in range(n):
            if j == m:
                break
            
            if word1[i] == word2[j]:
                res.append(i)
                j += 1
            elif not changed and matchSuffix[i + 1] >= m - j - 1:
                res.append(i)
                j += 1
                changed = True
        
        return res if j == m else []
            


