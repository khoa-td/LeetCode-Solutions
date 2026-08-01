class Solution:
    def winningPlayer(self, x: int, y: int) -> str:
        step = 0
        while x >= 0 and y >= 0:
            x -= 1
            y -= 4

            step += 1
        
        if step % 2 != 0:
            return "Bob"
        
        return "Alice"