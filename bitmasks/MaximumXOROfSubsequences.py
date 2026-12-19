def maxXorSubsequences(nums: List[int]) -> int:
    basis = [0] * 30

    for x in nums:
        for i in range(29, -1, -1):
            if not (x >> i) & 1:
                continue

            if basis[i] == 0:
                basis[i] = x
                break

            x ^= basis[i]

    best = 0
    for i in range(29, -1, -1):
        best = max(best, best ^ basis[i])

    return best

print(maxXorSubsequences(list(map(int, input().split()))))
