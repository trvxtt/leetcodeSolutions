# Last updated: 12/22/2026, 1:02:54 PM
class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        n = len(s)
        dp = [[0] * n for i in range(n)]


        for i in range(n):
            for j in range(n):
                if i == j:
                    dp[i][j] = 1
                if s[i] == s[j] and j == i+1:
                    dp[i][j] = 1
        
        for i in range(n-1, -1, -1):
            for j in range(i+1, n):
                if s[i] == s[j] and dp[i+1][j-1] == 1:
                    dp[i][j] = 1
                

        # print(dp)

        maxLen = 0
        maxI = 0
        maxJ = 0
        for i in range(n):
            for j in range(i+1, n):
                if j-i+1 >= maxLen and dp[i][j] == 1:
                    maxLen = j-i+1
                    maxI = i
                    maxJ = j


        return s[maxI:maxJ+1]
                
        

                              
    


        








