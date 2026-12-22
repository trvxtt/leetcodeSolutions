# Last updated: 12/22/2026, 1:00:57 PM
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = []

        for i in range(numRows):
            row = []
            for j in range(i+1):
                # print(i,j)
                if j == 0 or j == i:
                    row.append(1)
                else:
                    row.append(res[i-1][j]+res[i-1][j-1])

            res.append(row)

        return res
        