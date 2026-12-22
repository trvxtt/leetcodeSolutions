# Last updated: 12/22/2026, 12:58:53 PM
class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:

        dp = [0] * 9
        dp[0] = 1
        dp[1] = 10

        for i in range(2,9):
            temp = 9
            for j in range(1,i):
                temp *= (10-j)
            dp[i] = dp[i-1] + temp

        return dp[n]