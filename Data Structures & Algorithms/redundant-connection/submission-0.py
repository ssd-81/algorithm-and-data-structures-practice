class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        par = [i for i in range(len(edges)+1)]
        rank = [1 for _ in range(len(edges)+1)]

        def find(node1):
            curr = node1 

            while curr != par[curr]:
                par[curr] = par[par[curr]]
                curr = par[curr]
            return curr

        def merge(node1, node2):
            par1 = find(node1)
            par2 = find(node2)

            if par1 == par2:
                return False 
            if rank[node1] > rank[node2]:
                par[par2] = par1
                rank[node1] += rank[node2]
            else:
                par[par1] = par2
                rank[node2] += rank[node1]
            return True
        
        redundant_edge = None

        for e1, e2 in edges:
            if not merge(e1, e2):
                redundant_edge = [e1, e2]
        return redundant_edge