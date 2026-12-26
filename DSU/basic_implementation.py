class DisjointSetUnion:
    def __init__(self, N):
        self.parent = [i for i in range(N)] # 0 1 2 3...
        # only root values have correct size numbers
        self.size = [1] * N

    def find(self, x):
        # node is a parent of itself => no parent
        if x == self.parent[x]:
            return x

        # find the parent of this node using recursion
        root = self.find(self.parent[x])
        # Path Compression => instead of going all the way back to the main root, save it here
        # it will save the index of the final root, because after recursion completes it will return the idx
        self.parent[x] = root
        return root

    def union(self, a, b):
        # find parent index of node A and B
        root_a = self.find(a)
        root_b = self.find(b)

        # same group
        if root_a == root_b:
            return
        
        # Union by Size => prevent making connections longer by connection small tree to larger one 
        # instead of connection large tree to smaller
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.size[root_a] += self.size[root_b]
        # we are connecting B to A
        # change the root
        # value at root_b is the parent of B, change it to new root => "union"
        self.parent[root_b] = root_a
        print(self.parent)

u = DisjointSetUnion(6)
print(u.parent)
u.union(0, 1)
u.union(2, 3)
u.union(1, 3)
u.union(4, 5)

print(u.find(0) == u.find(3)) # True
print(u.find(1) == u.find(2)) # True
print(u.find(0) == u.find(5)) # False
print(u.find(4) == u.find(5)) # True

print('---------- path compression test -----------------')
u = DisjointSetUnion(6)
for i in range(1, 6):
    u.union(i, i - 1)
print(u.parent)
print(u.find(0))
print(u.parent)
