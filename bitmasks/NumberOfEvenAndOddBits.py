class Solution:
    def evenOddBit(self, n: int) -> list[int]:
        ans = [0, 0]
        for i in range(n.bit_length()):
            ans[i % 2] += n & 1
            n >>= 1

        return ans
