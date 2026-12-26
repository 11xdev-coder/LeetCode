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
            return

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a

class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        u = UF(26)
        for e in equations:
            if e[1] == '=':
                A = ord(e[0]) - ord('a')
                B = ord(e[3]) - ord('a')
                u.union(A, B)

        for e in equations:
            if e[1] == '!':
                A = ord(e[0]) - ord('a')
                B = ord(e[3]) - ord('a')
                if u.find(A) == u.find(B):
                    return False

        return True
