class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:
        
        balls = {}
        count = 0
        winner = set()
        for u, v in pick:
            balls[(u, v)] = balls.get((u, v), 0) + 1

            if balls[(u, v)] > u:
                winner.add(u)
        
        return len(winner)