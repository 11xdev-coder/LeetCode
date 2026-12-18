def countConsistentStrings(allowed: str, words: List[str]) -> int:
    def creat_mask(word):
        mask = 0
        for c in word:
            i = ord(c) - ord('a')
            mask |= 1 << i

        return mask

    mask = creat_mask(allowed)
    cnt = 0
    for word in words:
        word_mask = creat_mask(word)
        if (word_mask & mask) == word_mask:
            cnt += 1

    return cnt

allowed = input()
words = input().split()

print(countConsistentStrings(allowed, words))
