class UF:
    def __init__(self, N):
        self.parent = [i for i in range(N)]
        self.size = [1] * N
        self.components = N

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

        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a
        self.components -= 1

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        N = len(isConnected)
        uf = UF(N)
        for i in range(N):
            for j in range(i+1, N):
                if isConnected[i][j] == 1:
                    # union
                    uf.union(i, j)

        return uf.components
