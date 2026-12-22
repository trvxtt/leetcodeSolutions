# Last updated: 12/22/2026, 12:57:55 PM
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        n = len(nums)
        sumRange = 0

        for i in range(n):
            minSub = nums[i]
            maxSub = nums[i]
            for j in range(i+1,n):
                minSub = min(minSub, nums[j])
                maxSub = max(maxSub, nums[j])

                subRange = maxSub - minSub
                
                sumRange += subRange

        return sumRange
