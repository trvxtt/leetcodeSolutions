# Last updated: 12/22/2026, 1:00:52 PM
class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        m = len(triangle)
        n = len(triangle[m-1])
        f = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(m):
            n = len(triangle[i])
            for j in range(n):
                if i == 0 and j == 0:
                    f[i][j] = triangle[0][0]
                elif i != 0 and j == 0:
                    f[i][j] = f[i-1][0] + triangle[i][0]
                elif i == 0 and j != 0:
                    f[i][j] = 0
                elif j == n-1:
                    f[i][j] = f[i-1][n-2] + triangle[i][j]
                else:
                    f[i][j] = min(f[i-1][j]+triangle[i][j], f[i-1][j-1]+triangle[i][j])
        print(f[m-1])
        return min(f[m-1])
        
