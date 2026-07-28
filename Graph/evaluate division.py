from typing import List

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        my_set = set()
        my_dict = {}
        # Dùng dict để lưu danh sách kề dạng chuỗi: adj["a"] = ["b", "c"]
        from collections import defaultdict
        adj = defaultdict(list)

        for i in range(len(values)):
            u = equations[i][0]
            v = equations[i][1]

            adj[u].append(v)
            adj[v].append(u)

            my_set.add(u)
            my_set.add(v)

            my_dict[(u, v)] = values[i]
            if values[i] != 0:
                my_dict[(v, u)] = 1.0 / values[i]
        

        def cal_val(start, end) -> float:
    
            if start == end:
                return 1.0

            check.add(start)  

            for v in adj[start]:
                if v not in check and (start, v) in my_dict:
            
                    sub_res = cal_val(v, end)
            
                    if sub_res != -1.0:
                
                        return my_dict[(start, v)] * sub_res
            return -1.0

        res = []
        for u, v in queries:
            if u not in my_set or v not in my_set:
                res.append(-1.0)
            else:
                check = set() 
                res.append(cal_val(u, v))

        return res