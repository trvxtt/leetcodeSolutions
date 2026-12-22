# Last updated: 12/22/2026, 12:58:13 PM
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        
        n = len(nums)
        nums.sort()

        return (nums[-1] - 1) * (nums[-2] - 1)
