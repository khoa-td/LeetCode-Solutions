from collections import deque
class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        n = len(rooms)
        check = [False] * n
        sum_check = 0

        q = deque()
        q.append(0)
        
        check[0] = True

        while q:
            u = q.popleft()
            sum_check += u

            for v in rooms[u]:
                if check[v] == False:
                    check[v] = True
                    q.append(v)
        
        return sum_check == n * (n - 1) // 2
        
        