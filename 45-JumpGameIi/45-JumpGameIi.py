# Last updated: 12/22/2026, 1:01:51 PM
class Solution:
    def jump(self, nums: list[int]) -> int:
        
        n = len(nums)
        dp = [10**9] * n
        dp[0] = 0

        for i, num in enumerate(nums):
            for step in range(1,num+1):
                if i+step<n:
                    dp[i+step] = min(dp[i+step], dp[i]+1)

        print(dp)
        return dp[n-1]