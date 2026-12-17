def minBitFlips(start: int, goal: int) -> int:
    inc_bits = start ^ goal
    ans = 0
    while inc_bits:
        inc_bits &= inc_bits - 1
        ans += 1

    return ans

start, goal = map(int, input().split())
print(minBitFlips(start, goal))
