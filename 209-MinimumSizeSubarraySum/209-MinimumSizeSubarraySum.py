# Last updated: 12/22/2026, 1:00:21 PM
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        n = len(nums)
        minLength = inf

        l = 0
        r = 0
        currSum = nums[0]

        while l < n and r < n:
            if currSum < target:
                r += 1
                if r < n:
                    currSum += nums[r]
            else:
                minLength = min(minLength, r-l+1)
                currSum -= nums[l]
                l += 1

        if minLength == inf:
            return 0
        else:
            return minLength

        




