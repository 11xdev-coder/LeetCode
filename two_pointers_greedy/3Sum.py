def threeSum(nums: list[int]) -> list[list[int]]:
    N = len(nums)
    ans = []
    nums.sort()
    for x in range(N-2):
        if nums[x] > 0:
            break

        if x > 0 and nums[x] == nums[x-1]:
            continue

        y, z = x+1, N-1
        while y < z:
            total = nums[x] + nums[y] + nums[z]
            if total == 0:
                ans.append([nums[x], nums[y], nums[z]])
                y += 1
                z -= 1
                while y < z and nums[y] == nums[y-1]:
                    y += 1
            elif total < 0:
                y += 1
            else:
                z -= 1

    return ans

nums = list(map(int, input().split())) 
print(threeSum(nums))

