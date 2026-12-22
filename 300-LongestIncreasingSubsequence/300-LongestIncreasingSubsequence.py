# Last updated: 12/22/2026, 12:59:21 PM
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:

        n = len(nums)
        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j]+1)

        # print(dp)

        return max(dp)



