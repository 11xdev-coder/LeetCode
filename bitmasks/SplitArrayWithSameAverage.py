def splitArraySameAverage(nums: list[int]) -> bool:
    total = sum(nums)
    N = len(nums)

    def get_sums(A):
        sums = set()
        for mask in range(1, 1 << len(A)):
            s = 0
            length = 0
            for i in range(len(A)):
                if (mask >> i) & 1:
                    s += A[i]
                    length += 1

            sums.add((s, length))
        return sums

    mid = N // 2
    nums = nums[:-1]
    left = get_sums(nums[:mid])
    right = get_sums(nums[mid:])
    left_values = set()

    for s, length in left:
        value = s * N - total * length
        if value == 0:
            return True
        
        left_values.add(value)

    for s, length in right:
        value = s * N - total * length
        if value == 0 or -value in left_values:
            return True

    return False

nums = list(map(int, input().split()))
print(splitArraySameAverage(nums))
