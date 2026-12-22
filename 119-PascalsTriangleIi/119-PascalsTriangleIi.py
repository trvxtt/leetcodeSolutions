# Last updated: 12/22/2026, 1:00:55 PM
class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        res = []

        for i in range(rowIndex+1):
            row = []
            for j in range(i+1):
                if j == 0 or j == i:
                    row.append(1)
                else:
                    row.append(res[i-1][j]+res[i-1][j-1])
            res.append(row)

        return res[rowIndex]
