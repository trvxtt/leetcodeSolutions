# Last updated: 12/22/2026, 12:58:44 PM
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        
        nums.sort()
        n = len(nums)

        res = max(nums[0]*nums[1]*nums[-1], nums[-1]*nums[-2]*nums[-3])

        return res