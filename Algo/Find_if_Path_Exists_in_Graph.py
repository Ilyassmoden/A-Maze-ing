
class Solution:

    def validPath(self, n: int, 
        edges: list[list[int]], source: int, destination: int) -> bool:
        graph = {}

        for i in range(n):
            graph[i] = []

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        return True

n = 4


edges = [
    [0, 1],
    [0, 2],
    [2, 3]
]
source = 0
destination = 3
past = Solution()
past.validPath(n,edges,source,destination)