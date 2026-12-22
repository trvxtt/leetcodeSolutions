# Last updated: 12/22/2026, 1:01:17 PM
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        f = [[0 for _ in range(n)] for _ in range(m)]
        print(m,n)
        print(f)
        for i in range(m):
            for j in range(n):
                print(i,j)
                if i == 0 and j != 0: 
                    f[i][j] = f[i][j-1]+grid[i][j]
                elif j == 0 and i != 0:
                    f[i][j] = f[i-1][j]+grid[i][j]
                elif i == 0 and j == 0: 
                    f[i][j] = grid[0][0]
                else:
                    f[i][j] = min(f[i-1][j]+grid[i][j], f[i][j-1]+grid[i][j])
        return f[m-1][n-1]


        