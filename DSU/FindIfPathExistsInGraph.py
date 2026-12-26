
class UF:
    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.size = [1] * N

    # path compression
    def find(self, x):
        if x == self.parent[x]:
            return x

        root = self.find(self.parent[x])
        self.parent[x] = root

        return root

    def union(self, A, B):
        root_a = self.find(A)
        root_b = self.find(B)

        if root_a == root_b:
            return

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        # connect smaller (B) to larger (A)
        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        uf = UF(n)
        for u, v in edges:
            uf.union(u, v)

        return uf.find(source) == uf.find(destination)
