# Last updated: 12/25/2026, 11:55:58 AM
1class Solution:
2    def change(self, amount: int, coins: list[int]) -> int:
3
4        n = len(coins)
5        dp = [0] * (amount+1)
6        dp[0] = 1
7
8        for coin in coins:
9            for i in range(coin, amount+1):
10                dp[i] += dp[i-coin]
11
12        # print(dp)
13        return dp[amount]
14
15        
16            
17                    
18                 
19
20
21
22