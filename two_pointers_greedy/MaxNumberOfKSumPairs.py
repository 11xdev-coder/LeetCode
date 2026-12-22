def maxOperations(nums: List[int], k: int) -> int:
    nums.sort()
    ans = 0
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[l] + nums[r]

        if s == k:
            l += 1
            r -= 1
            ans += 1
        elif s < k:
            l += 1
        else:
            r -= 1

    return ans 


nums = list(map(int, input().split()))
k = int(input())
print(maxOperations(nums, k))
