class Solution:
    def compress(self, chars: list[str]) -> int:
        r, w = 1, 0
        cnt = 1
        while r <= len(chars):
            if r == len(chars) or chars[r] != chars[r-1]:
                chars[w] = chars[r-1]
                w += 1
                if cnt >= 2:
                    for c in str(cnt):
                        chars[w] = c
                        w += 1

                cnt = 0    
            
            r += 1
            cnt += 1
            

        return w
