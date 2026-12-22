# Last updated: 12/22/2026, 1:01:31 PM
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        
        currSum = nums[0]
        maxSum = nums[0]

        for i in range(1,len(nums)):
            currSum = max(currSum + nums[i], nums[i])
            maxSum = max(currSum, maxSum)

        return maxSum
                

        

        
        
            
            


