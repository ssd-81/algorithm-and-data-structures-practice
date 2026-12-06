class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        parents = [i for i in range(n)]
        rank = [1] * n

        components = n  

        for e1, e2 in edges:

            if parents[e1] == parents[e2]:
                continue 
            
            if rank[e1] > rank[e2]:
                parents[e2] = parents[e1]
                rank[e1] += rank[e2]
            else:
                parents[e1] = parents[e2]
                rank[e2] += rank[e1]
            components -= 1
        return components