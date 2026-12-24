class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True

        sub = 0
        for r in range(len(t)):
            if s[sub] == t[r]:
                sub += 1
                if sub == len(s):
                    return True

        return sub == len(s)
