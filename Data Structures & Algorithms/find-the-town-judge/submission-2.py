class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int: 
        incoming = {key: 0 for key in range(1, n + 1)}
        outgoing = {key: 0 for key in range(1, n + 1)}

        for p1, p2 in trust:
            incoming[p2] += 1 
            outgoing[p1] += 1
        
        for node in range(1, n+1):
            if incoming[node] == n -1 and outgoing[node] == 0:
                return node 
            
        return -1 