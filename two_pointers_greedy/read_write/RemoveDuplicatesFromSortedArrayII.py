class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        w = min(2, len(nums))
        for r in range(2, len(nums)):
            if nums[r] != nums[w-2]:
                nums[w] = nums[r]
                w += 1

        return w
