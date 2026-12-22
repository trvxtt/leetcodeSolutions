# Last updated: 12/22/2026, 1:00:29 PM
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        
        currMin = nums[0]
        currMax = nums[0]
        globalMax = currMax

        for i in range(1,len(nums)):
            newMin = min(currMin*nums[i], currMax*nums[i], nums[i])
            newMax = max(currMax*nums[i], currMin*nums[i], nums[i])

            currMax = newMax
            currMin = newMin

            globalMax = max(currMax, globalMax)

        return globalMax