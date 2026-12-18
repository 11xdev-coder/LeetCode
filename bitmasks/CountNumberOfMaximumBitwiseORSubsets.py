def countMaxOrSubsets(nums: list[int]) -> int:
    ans, current, max_or = 0, 0, 0
    
    for mask in range(1, 1 << len(nums)):
        current = 0
        for i in range(len(nums)):
            if (mask >> i) & 1:
                current |= nums[i]

        if current == max_or:
            ans += 1
        elif current > max_or:
            max_or = current
            ans = 1

    return ans 

print(countMaxOrSubsets(list(map(int, input().split()))))
