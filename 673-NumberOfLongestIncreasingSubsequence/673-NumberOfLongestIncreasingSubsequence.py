# Last updated: 12/23/2026, 9:58:34 AM
class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        
        dp = [1] * len(nums)
        count = [1] * len(nums)

        for i in range(1,len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        count[i] = count[j] 
                    elif dp[j] + 1 == dp[i]:
                        count[i] += count[j]

        res = 0
        
        for i in range(len(nums)):
            if dp[i] == max(dp):
                res += count[i]

        return res

        
                    
        
    


        


            

