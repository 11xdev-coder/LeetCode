class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        i, j = 0, 0
        ans = []
        nums1.sort()
        nums2.sort()
        while i < len(nums1) and j < len(nums2):
            if i > 0 and nums1[i] == nums1[i-1]:
                i+=1
                continue
            
            if nums1[i] == nums2[j]:
                ans.append(nums1[i])
                i += 1
                j += 1
            elif nums1[i] > nums2[j]:
                j += 1
            else:
                i += 1

        return ans
