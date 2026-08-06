class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        if n % 10 == 0:
            return n
        
        term = (n // 10 + 1) * 10

        def product_dgt(x : int) -> int:
            res = 1
            while x:
                res *= (x % 10)
                x = x // 10
            
            return res
        
        for i in range(n, term):
            if product_dgt(i) % t == 0:
                return i
        return term