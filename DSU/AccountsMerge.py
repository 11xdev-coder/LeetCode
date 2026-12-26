from collections import defaultdict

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

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.size[root_a] += self.size[root_b]
        self.parent[root_b] = root_a

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        idx = {}
        owners = defaultdict(str)
        # assign idx
        for acc in accounts:
            for email in acc[1:]:
                if email not in idx:
                    idx[email] = len(idx)

                owners[email] = acc[0]

        # union emails
        u = UF(len(idx))
        for acc in accounts:
            for i in range(1, len(acc)-1):
                u.union(idx[acc[i]], idx[acc[i+1]])
                
        # regroup
        ans = []
        groups = defaultdict(list)
        for mail, i in idx.items():
            root = u.find(i)
            name = owners[mail]
            groups[(root, name)].append(mail)

        # build ans
        for (root, name), emails in groups.items():
            ans.append([name] + sorted(emails))

        return ans
