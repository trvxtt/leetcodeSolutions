# Last updated: 12/22/2026, 12:59:42 PM
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        m = len(matrix)
        n = len(matrix[0])
        r = m-1
        c = n-1

        for i in range(m):
            if matrix[i][0] >= target:
                r = i
                break
        
        for j in range(n):
            if matrix[0][j] >= target:
                c = j
                break

        # print(r,c)

        for i in range(r+1):
            for j in range(c+1):
                if matrix[i][j] == target:
                    return True

        return False

