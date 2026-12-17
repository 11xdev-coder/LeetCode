def hammingWeight(n: int) -> int:
    ans = 0
    while n > 0:
        n = n & (n-1)
        ans += 1
        
    return ans

N = int(input())
print(hammingWeight(N))
