# Last updated: 12/22/2026, 12:58:31 PM
class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        
        n = len(arr)
        res = inf

        dp = [1] * n

        for i in range(1,n):
            if arr[i] > arr[i-1]:
                dp[i] = dp[i-1] + 1

        # print(dp)

        mountain = [1] * n
        for i in range(1,n):
            if dp[i-1] != 1 and arr[i-1] > arr[i]:
                mountain[i] = dp[i-1] + 1
                dp[i] = dp[i-1] + 1
        
        if max(mountain) == 1:
            return 0
        else:
            return max(mountain)
            

        