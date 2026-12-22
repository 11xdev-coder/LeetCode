def twoSum(numbers: list[int], target: int) -> list[int]:
    l, r = 0, len(numbers) - 1

    while l <= r:
        s = numbers[l] + numbers[r]
        if s == target:
            return (l+1, r+1)

        if s < target:
            l += 1
        else:
            r -= 1

    return (l+1, r+1)

numbers = list(map(int, input().split()))
target = int(input())
print(twoSum(numbers, target))
