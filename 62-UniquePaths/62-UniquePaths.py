# Last updated: 12/22/2026, 1:01:27 PM
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        paths = 0
        f = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    f[i][j] = 1
                elif i == 0 and j != 0:
                    f[i][j] = 1
                elif i != 0 and j == 0:
                    f[i][j] = 1
                else:
                    f[i][j] = f[i-1][j] + f[i][j-1]
        return f[m-1][n-1]

        