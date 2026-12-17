def isPowerOfTwo(n: int) -> bool:
    return n > 0 and n & (n-1) == 0

N = int(input())
print(isPowerOfTwo(N))
