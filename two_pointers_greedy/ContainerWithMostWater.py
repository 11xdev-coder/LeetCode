def maxArea(height: list[int]) -> int:
    ans = 0
    l, r = 0, len(height) - 1
    while l <= r:
        area = min(height[l], height[r]) * (r - l)
        ans = max(area, ans)

        if height[l] < height[r]:
            l += 1
        else:
            r -= 1

    return ans

height = list(map(int, input().split()))
print(maxArea(height))
