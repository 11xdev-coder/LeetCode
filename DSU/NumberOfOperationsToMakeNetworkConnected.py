class UF:
    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.size = [1] * N
        self.components = N
        self.extra = 0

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
            self.extra += 1
            return

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a
        self.components -= 1

    def cables(self):
        need = self.components - 1
        if self.extra >= need:
            return need
        return -1

class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        u = UF(n)
        for a, b in connections:
            u.union(a, b)

        return u.cables()
        
