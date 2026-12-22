# Last updated: 12/22/2026, 1:02:51 PM
class Solution:
    def convert(self, s: str, numRows: int) -> str:

        # if numRows == 1:
        #     return s

        # n = len(s)
        # numCols = (numRows - 1) * (n//(2*numRows - 2) + 1) 
        # matrix = [[-1] * numCols for i in range(numRows)]
        # listS = list(s)
        # r = 0
        # c = 0

        # for c in range(numCols):
        #     if c % (numRows - 1) == 0:
        #         for r in range(0, numRows):
        #             if listS:
        #                 matrix[r][c] = listS[0]
        #                 listS.pop(0)
        #             else:
        #                 break

        #     if c % (numRows - 1) != 0:
        #         r = (numRows - 1) - c % (numRows - 1) 
        #         if listS:
        #             matrix[r][c] = listS[0]
        #             listS.pop(0)
        #         else:
        #             break

        # # print(matrix)

        # res = ""
        # for r in range(numRows):
        #     for c in range(numCols):
        #         if matrix[r][c] != -1:
        #             res += matrix[r][c]
                
        # return res

        rows = [""] * numRows
        currentRow = 0
        direction = 0

        if numRows == 1:
            return s

        for char in s:
            rows[currentRow] += char

            if currentRow == 0:
                direction = 1
            elif currentRow == numRows - 1:
                direction = -1

            currentRow += direction

        return ("".join(rows))



