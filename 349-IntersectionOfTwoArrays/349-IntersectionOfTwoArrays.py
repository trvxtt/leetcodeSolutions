# Last updated: 12/22/2026, 12:59:02 PM
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res =[]
        for num in nums1:
            if num in nums2 and num not in res:
                res.append(num)
            else: continue
        return res