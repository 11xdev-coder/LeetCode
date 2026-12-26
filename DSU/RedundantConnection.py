
class UF:
    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.size = [1] * N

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
            return True

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a
        return False

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        u = UF(len(edges))
        for a, b in edges:
            if u.union(a-1, b-1):
                return [a, b]
