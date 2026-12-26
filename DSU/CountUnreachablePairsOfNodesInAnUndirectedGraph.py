class UF:
    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.size = [1] * N
        self.pairs = N * (N-1) // 2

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

        self.pairs -= self.size[root_a] * self.size[root_b]
        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a

class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        u = UF(n)
        for a, b in edges:
            u.union(a, b)
        
        return u.pairs
