class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        w = 0
        for r in range(len(nums)):
            if nums[w] != nums[r]:
                w += 1
                nums[w] = nums[r]

        return w+1
