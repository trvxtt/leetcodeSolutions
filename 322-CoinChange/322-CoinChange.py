# Last updated: 12/22/2026, 12:59:20 PM
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        
        dp = [float(inf)] * (amount+1)
        dp[0] = 0

        for i in range(amount+1):
            if dp[i] == float(inf):
                continue
                
            for coin in coins:
                if i+coin <= amount:
                    dp[i+coin] = min(dp[i+coin], dp[i]+1)

        print(dp)

        if dp[amount] == float(inf):
            return -1
        else:
            return dp[amount]