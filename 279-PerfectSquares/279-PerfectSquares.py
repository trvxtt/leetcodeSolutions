# Last updated: 12/22/2026, 12:59:26 PM
class Solution:
    def numSquares(self, n: int) -> int:
        
        dp = [inf] * (n+1)
        dp[0] = 0

        for i in range(1, n+1):
            if int(sqrt(i))**2 == i:
                dp[i] = 1
                continue

            m = int(sqrt(i))
            for j in range(1, m+2):
                if i - j**2 >= 0:
                    dp[i] = min(dp[i], dp[i-j**2]+1)

        return dp[n]