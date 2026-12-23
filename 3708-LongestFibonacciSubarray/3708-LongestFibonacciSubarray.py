# Last updated: 12/23/2026, 9:58:06 AM
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        n = len(nums)

        dp = [1] * n
        dp[0] = 1
        dp[1] = 2

        for i in range(2, n):
            if nums[i] == nums[i-1] + nums[i-2]:
                dp[i] = dp[i-1] + 1
            else:
                if dp[i-1] == 1:
                    dp[i] = 2
                
                if dp[i-1] == 2 and i+1<n:
                    if nums[i-1] + nums[i] == nums[i+1]:
                        dp[i] = 2
                    else:
                        dp[i] = 1

        # print(dp)
        return max(dp)
        